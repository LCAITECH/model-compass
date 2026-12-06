from conftest import ACCESS_ROUTES_DIR, DATASET_DIR
from decision.access import recommend_access
from decision.domain import (
    AccessContext,
    AccessRequirement,
    AccessRoute,
    Capability,
    CloudProvider,
    Eligibility,
    Evidence,
    EvidenceStatus,
    Intensity,
    RequirementKind,
    RouteEligibilityState,
    RouteNote,
    UseMode,
    WorkloadType,
)
from decision.loader import load_access_routes, load_dataset

MODELS = {model.id: model for model in load_dataset(DATASET_DIR)}
ROUTES = load_access_routes(ACCESS_ROUTES_DIR)


def _context(**overrides):
    defaults = dict(
        use_mode=UseMode.API_INTEGRATION,
        workload_type=WorkloadType.INTERACTIVE,
        intensity=Intensity.OCCASIONAL,
        subscriptions=(),
        has_api_billing=None,
        cloud_accounts=(),
        program_memberships=(),
        has_gpu_infrastructure=None,
    )
    defaults.update(overrides)
    return AccessContext(**defaults)


def _direct_api_route_only(model_id):
    # claude-opus-5 now has multiple real routes (direct API + cloud_hosted
    # patterns from the catalog expansion) -- these tests are about
    # single-route eligibility-state behavior, not the multi-route bucket
    # logic (covered separately below), so isolate the one direct_api route.
    return [route for route in ROUTES if route.model_id == model_id and route.access.surface.value == "direct_api"]


def test_currently_eligible_when_requirement_met():
    model = MODELS["claude-opus-5"]
    recommendation = recommend_access(model, _context(has_api_billing=True), _direct_api_route_only(model.id))

    [entry] = recommendation.routes
    assert entry.state == RouteEligibilityState.CURRENTLY_ELIGIBLE
    assert entry.unmet_requirements == ()


def test_requires_onboarding_when_requirement_declared_false():
    model = MODELS["claude-opus-5"]
    recommendation = recommend_access(model, _context(has_api_billing=False), _direct_api_route_only(model.id))

    [entry] = recommendation.routes
    assert entry.state == RouteEligibilityState.REQUIRES_ONBOARDING
    assert len(entry.unmet_requirements) == 1


def test_unknown_never_counts_as_satisfied():
    """None ("unknown") must behave exactly like an explicit False -- spec Part 5.2.1."""
    model = MODELS["claude-opus-5"]
    recommendation = recommend_access(model, _context(has_api_billing=None), _direct_api_route_only(model.id))

    [entry] = recommendation.routes
    assert entry.state == RouteEligibilityState.REQUIRES_ONBOARDING


def test_consumer_subscription_matches_declared_plan():
    model = MODELS["gemini-3.1-pro-preview"]  # direct API + AI Studio and Gemini app (Pro/Ultra)
    recommendation = recommend_access(
        model, _context(has_api_billing=True, subscriptions=("google-ai-pro",)), ROUTES
    )

    by_surface = {entry.route.access.surface.value: entry.state for entry in recommendation.routes}
    assert by_surface["direct_api"] == RouteEligibilityState.CURRENTLY_ELIGIBLE
    assert by_surface["playground_or_studio"] == RouteEligibilityState.CURRENTLY_ELIGIBLE
    assert by_surface["consumer_subscription"] == RouteEligibilityState.CURRENTLY_ELIGIBLE


def test_consumer_subscription_unmet_without_declared_plan():
    model = MODELS["gemini-3.1-pro-preview"]  # direct API + AI Studio and Gemini app (Pro/Ultra)
    recommendation = recommend_access(model, _context(has_api_billing=True), ROUTES)

    by_surface = {entry.route.access.surface.value: entry.state for entry in recommendation.routes}
    assert by_surface["direct_api"] == RouteEligibilityState.CURRENTLY_ELIGIBLE
    assert by_surface["playground_or_studio"] == RouteEligibilityState.REQUIRES_ONBOARDING
    assert by_surface["consumer_subscription"] == RouteEligibilityState.REQUIRES_ONBOARDING


def test_summary_highlights_unique_confirmed_direct_api():
    model = MODELS["claude-opus-5"]
    recommendation = recommend_access(model, _context(has_api_billing=True), ROUTES)

    assert recommendation.summary.bucket_state == RouteEligibilityState.CURRENTLY_ELIGIBLE
    assert recommendation.summary.highlighted_route is not None
    assert recommendation.summary.highlighted_route.access.surface.value == "direct_api"


def test_summary_falls_back_to_requires_onboarding_bucket():
    model = MODELS["claude-opus-5"]
    recommendation = recommend_access(model, _context(has_api_billing=False), ROUTES)

    assert recommendation.summary.bucket_state == RouteEligibilityState.REQUIRES_ONBOARDING
    assert recommendation.summary.highlighted_route is not None


def test_summary_shows_neutral_count_with_two_eligible_routes_neither_uniquely_direct_api():
    model = MODELS["claude-opus-5"]
    template = next(route for route in ROUTES if route.model_id == "claude-opus-5")
    second_direct_api_route = AccessRoute(
        route_id="zz-second-direct-api",
        provider=template.provider,
        model_id=model.id,
        access=template.access.__class__(
            surface=template.access.surface,  # also direct_api -- now two compete
            access_method="second API key",
            capabilities=template.access.capabilities,
            guide_ref=template.access.guide_ref,
        ),
        eligibility=template.eligibility,
        economics=template.economics,
        evidence=template.evidence,
    )

    recommendation = recommend_access(
        model, _context(has_api_billing=True), [template, second_direct_api_route]
    )

    assert recommendation.summary.bucket_size == 2
    assert recommendation.summary.highlighted_route is None


def test_no_routes_for_a_model_returns_explicit_empty_state():
    # Every real model now has at least one route, so exclude
    # gpt-6-1-terra's own routes from the catalog handed to the advisor --
    # still proves the empty-state path with real route data for other
    # models present, not just an empty list. (Was gpt-5-mini until it
    # shut down on 2026-12-11, Iteration #50.)
    model = MODELS["gpt-6-1-terra"]
    other_routes = [route for route in ROUTES if route.model_id != model.id]
    recommendation = recommend_access(model, _context(), other_routes)

    assert recommendation.routes == ()
    assert recommendation.summary.bucket_state is None
    assert recommendation.summary.highlighted_route is None


def test_enterprise_governance_routes_are_never_shown():
    model = MODELS["claude-opus-5"]
    enterprise_route = _make_enterprise_route(model.id)

    recommendation = recommend_access(model, _context(has_api_billing=True), [enterprise_route])

    assert recommendation.routes == ()


def test_cloud_account_requires_onboarding_without_declared_account():
    """No cloud_hosted route exists in the sample dataset yet (spec 5.1 --
    Bedrock/Vertex/Foundry were left out pending per-model_id evidence), so
    this exercises the CLOUD_ACCOUNT branch with a synthetic route --
    same pattern as _make_enterprise_route below.
    """
    model = MODELS["claude-opus-5"]
    route = _make_cloud_hosted_route(model.id, provider_value="aws")

    without_account = recommend_access(model, _context(), [route])
    [entry] = without_account.routes
    assert entry.state == RouteEligibilityState.REQUIRES_ONBOARDING
    assert entry.unmet_requirements[0].value == CloudProvider.AWS

    with_account = recommend_access(model, _context(cloud_accounts=(CloudProvider.AWS,)), [route])
    [entry] = with_account.routes
    assert entry.state == RouteEligibilityState.CURRENTLY_ELIGIBLE

    with_wrong_account = recommend_access(model, _context(cloud_accounts=(CloudProvider.GCP,)), [route])
    [entry] = with_wrong_account.routes
    assert entry.state == RouteEligibilityState.REQUIRES_ONBOARDING


def test_currently_eligible_routes_sort_before_requires_onboarding():
    model = MODELS["gemini-3.1-pro-preview"]  # direct API + AI Studio and Gemini app (Pro/Ultra)
    recommendation = recommend_access(model, _context(has_api_billing=True), ROUTES)

    states = [entry.state for entry in recommendation.routes]
    assert states == sorted(states, key=lambda s: s != RouteEligibilityState.CURRENTLY_ELIGIBLE)


def _make_cloud_hosted_route(model_id: str, provider_value: str) -> AccessRoute:
    template = next(route for route in ROUTES if route.model_id == "claude-opus-5")
    return AccessRoute(
        route_id="fake-cloud-hosted-route",
        provider="AWS",
        model_id=model_id,
        access=template.access.__class__(
            surface=template.access.surface,
            access_method="AWS Bedrock InvokeModel/Converse",
            capabilities=(Capability.DEPLOY,),
            guide_ref="aws-bedrock#claude",
        ),
        eligibility=Eligibility(
            requirements=(
                AccessRequirement(kind=RequirementKind.CLOUD_ACCOUNT, value=CloudProvider(provider_value)),
            ),
            region_scope=template.eligibility.region_scope,
        ),
        economics=template.economics,
        evidence=Evidence(
            source_url="https://example.com",
            consulted_at="2026-08-11",
            status=EvidenceStatus.CONFIRMED,
            caveat="test fixture",
        ),
    )


def _make_enterprise_route(model_id: str) -> AccessRoute:
    template = next(route for route in ROUTES if route.model_id == "claude-opus-5")
    return AccessRoute(
        route_id="fake-enterprise-route",
        provider=template.provider,
        model_id=model_id,
        access=template.access.__class__(
            surface=template.access.surface,
            access_method=template.access.access_method,
            capabilities=(Capability.ENTERPRISE_GOVERNANCE,),
            guide_ref=template.access.guide_ref,
        ),
        eligibility=Eligibility(requirements=(), region_scope=template.eligibility.region_scope),
        economics=template.economics,
        evidence=Evidence(
            source_url="https://example.com",
            consulted_at="2026-08-11",
            status=EvidenceStatus.CONFIRMED,
            caveat="test fixture",
        ),
    )


# 2026-11-01: use_mode, workload_type and intensity used to be collected and
# ignored. Each now adds a note read from a documented route field; none
# reorders the routes. claude-haiku-5-5 has a direct API route (production
# allowed, automation documented, per-token billing) and a Claude subscription
# route (no production, no automation, subscription quota).


def _notes(**overrides):
    model = MODELS["claude-haiku-5-5"]
    recommendation = recommend_access(model, _context(**overrides), ROUTES)
    return {entry.route.access.surface.value: entry.notes for entry in recommendation.routes}


def test_building_on_it_flags_routes_that_forbid_production():
    notes = _notes(use_mode=UseMode.API_INTEGRATION)

    assert RouteNote.NOT_FOR_PRODUCTION in notes["consumer_subscription"]
    assert RouteNote.NOT_FOR_PRODUCTION not in notes["direct_api"]


def test_using_it_yourself_marks_the_subscription_as_a_fit():
    notes = _notes(use_mode=UseMode.MANUAL)

    assert RouteNote.FOR_PERSONAL_USE in notes["consumer_subscription"]
    assert RouteNote.NOT_FOR_PRODUCTION not in notes["consumer_subscription"]
    assert notes["direct_api"] == ()


def test_batch_or_agent_work_flags_routes_without_documented_automation():
    for workload in (WorkloadType.BATCH, WorkloadType.AGENTIC):
        notes = _notes(use_mode=UseMode.PROTOTYPE, workload_type=workload)

        assert notes["consumer_subscription"] == (RouteNote.NO_AUTOMATION,)
        assert notes["direct_api"] == ()


def test_heavy_use_flags_quotas_not_published_in_tokens():
    for intensity in (Intensity.FREQUENT, Intensity.INTENSIVE):
        notes = _notes(use_mode=UseMode.PROTOTYPE, intensity=intensity)

        assert notes["consumer_subscription"] == (RouteNote.QUOTA_NOT_IN_TOKENS,)
        assert notes["direct_api"] == ()


def test_light_exploratory_prototyping_adds_no_note():
    notes = _notes(use_mode=UseMode.PROTOTYPE, workload_type=WorkloadType.EXPLORATORY, intensity=Intensity.OCCASIONAL)

    assert all(entry_notes == () for entry_notes in notes.values())


def test_notes_never_reorder_the_routes():
    model = MODELS["claude-haiku-5-5"]
    quiet = recommend_access(model, _context(use_mode=UseMode.PROTOTYPE), ROUTES)
    busy = recommend_access(
        model, _context(use_mode=UseMode.AUTOMATION, workload_type=WorkloadType.AGENTIC, intensity=Intensity.INTENSIVE), ROUTES
    )

    assert [e.route.route_id for e in quiet.routes] == [e.route.route_id for e in busy.routes]
