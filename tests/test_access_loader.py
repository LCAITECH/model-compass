import re

import pytest

from conftest import ACCESS_ROUTES_DIR, SUBSCRIPTIONS_DIR
from conftest import DATASET_DIR as MODELS_DIR
from decision.domain import AccessRoute, RequirementKind, SubscriptionPlan
from decision.loader import (
    DatasetValidationError,
    load_access_route_file,
    load_access_routes,
    load_dataset,
    load_subscription_file,
    load_subscriptions,
    validate_route_references,
    validate_subscription_references,
)


def test_loads_all_real_access_routes():
    routes = load_access_routes(ACCESS_ROUTES_DIR)

    # 4 from v1 + 23 base-pattern + 29 secondary-pattern routes from the
    # catalog expansion (ACCESS_CATALOG_COVERAGE_RESEARCH_2026-08-12.md's
    # implementation contract), + 4 more reopening the claude-fable-5
    # exclusion once Anthropic's own Transparency Hub (and AWS/GCP/Azure's
    # own docs) confirmed it on Bedrock/Vertex/Foundry/Claude subscription
    # -- see HANDOFF.md, session 12. + 1 more (gemini-3.7-flash's
    # direct_api route, same pattern as the rest of the Gemini family)
    # admitted 2026-08-13. + 4 more (claude-fable-5-1: direct API, Claude
    # subscription, AWS Bedrock, Microsoft Foundry) admitted 2026-09-01 --
    # Google Cloud Vertex deliberately not added, its own partner-models
    # page didn't yet mention 5.1 when checked (IMPLEMENTATION_NOTES.md,
    # Iteration #16). + 1 more (gemini-3.8-flash's direct_api route, same
    # pattern as the rest of the Gemini family) admitted 2026-09-02. + 1
    # more (gpt-6-astra's direct_api route, gated by the first real use of
    # RequirementKind.PROGRAM_MEMBERSHIP in this catalog) admitted
    # 2026-09-04 (IMPLEMENTATION_NOTES.md, Iteration #18), later relaxed to
    # api_billing_linked on 2026-09-07 (Iteration #19, same route, not a new
    # one). + 1 more (qwen3.8-max's direct_api route, first Alibaba Cloud
    # entry in this catalog) admitted 2026-09-08. + 8 more (claude-sonnet-5-5
    # and claude-opus-5-5: direct API, AWS Bedrock, Google Vertex, Microsoft
    # Foundry each) admitted 2026-10-04, every cloud confirmed on its own
    # official docs, not just Anthropic's model page.
    # + 4 more (gpt-6-1-sol, gpt-6-luna, gpt-5-6-terra, gpt-5-6-luna direct_api)
    # admitted 2026-10-07. + 4 more (claude-haiku-5-5: direct API, AWS
    # Bedrock, Google Vertex, Microsoft Foundry) admitted 2026-10-08, each
    # cloud confirmed on its own official docs.
    # + 1 (gemini-4-argon direct_api) admitted 2026-10-14.
    # + 10 subscription routes admitted 2026-10-14 for the subscription-vs-API
    # section, each named exactly on its plan page: claude-opus-5-5 and
    # claude-haiku-5-5 (Claude), gemini-4-argon (Gemini app and AI Studio),
    # and six GPT models in ChatGPT.
    # - 1 (gemini-2.5-pro-ai-studio) removed 2026-10-15: no plan page names
    #   the model, and Gemini 2.5 is restricted to existing users.
    # + 4 direct_api routes admitted 2026-10-15: muse-wonder-1.0 and
    #   muse-spark-1.3 (Meta Model API), qwen3.8-flash and qwen3.7-plus.
    # + 1 (gemini-3.1-pro-preview in the Gemini app) 2026-10-15: Google's
    #   API model list gives the id the name the plan pages use (Iteration #34).
    # + 1 direct_api route 2026-10-22: qwen3.7-flash (Iteration #36).
    # + 1 (gemini-4-argon in Google Antigravity) 2026-10-22 (Iteration #37).
    # + 1 (gemini-3.6-flash in the Gemini app, Google AI Plus) 2026-10-22.
    # + 1 (claude-fable-5-1 on Google Cloud Vertex AI) 2026-10-23: Google's
    #   own model page now lists it (Iteration #16's revisit).
    # + 1 direct_api route 2026-10-27: gpt-6-1-terra (Iteration #38).
    # + 10 routes 2026-11-10 (Iteration #42): claude-fable-5-2 (5),
    #   gemini-4-carbon (4), muse-ember-1.0 (1).
    # + 2 routes: mistral-large-4, direct API and self-hosted (Iteration #45).
    # + 5 routes 2026-11-20 (Iteration #46): gemini-4-hydrogen (direct API,
    #   AI Studio, Gemini app, Antigravity, Vertex AI).
    # - 4 routes 2026-11-30 (Iteration #48): claude-sonnet-4-5 shut down
    #   (direct API, Bedrock, Vertex AI, Foundry).
    # - 4 routes 2026-12-01..03 (Iteration #49): gemini-2.5-pro and
    #   gemini-2.5-flash shut down (direct API each); gemini-4-argon leaves
    #   Antigravity (Enterprise only) and the Gemini app.
    # + 2 direct_api routes 2026-12-09 (Iteration #51): qwen4-35b-a3b and
    #   muse-ember-1.1.
    # - 3 routes 2026-12-11 (Iteration #52): gpt-5, gpt-5-mini and
    #   gpt-5-nano shut down (direct API each).
    # + 2 routes 2026-12-12: gpt-6-3-astra (direct API and ChatGPT subscription).
    # - 2 routes 2026-12-15 (Iteration #54): gemini-4-argon shut down (direct
    #   API and AI Studio).
    # + 9 routes 2026-12-16 (Iteration #56): gpt-6-2-sol (direct API and ChatGPT),
    #   qwen4-max (direct API), gemini-4-neon (direct API, AI Studio, Gemini app,
    #   Antigravity, Vertex AI) and gpt-6-1-terra in ChatGPT.
    # - 2 routes 2026-12-25 (Iteration #59): gpt-5-6-sol and gpt-5-6-terra leave ChatGPT
    #   (retired in Chat/Work/Codex on 2026-12-23; the API is not affected).
    assert len(routes) == 128  # +9 routes 2026-12-22 (bot): claude-opus-5-6 and claude-sonnet-5-6
    assert all(isinstance(route, AccessRoute) for route in routes)
    model_ids_with_direct_api = {route.model_id for route in routes if route.route_id.endswith("-direct-api")}
    assert len(model_ids_with_direct_api) == 51  # one per model in the dataset


def test_loads_all_real_subscriptions():
    plans = load_subscriptions(SUBSCRIPTIONS_DIR)

    # Max and Ultra split into their 5x/20x tiers, ChatGPT added (2026-10-14).
    # + google-ai-plus (2026-10-22).
    assert len(plans) == 11
    assert all(isinstance(plan, SubscriptionPlan) for plan in plans)
    assert {plan.plan_id for plan in plans} == {
        "google-ai-pro",
        "google-ai-ultra-5x",
        "google-ai-ultra-20x",
        "claude-pro",
        "claude-max-5x",
        "claude-ultra",
        "chatgpt-plus",
        "chatgpt-pro-100",
        "chatgpt-pro-200",
        "chatgpt-pro-500",
        "google-ai-plus",
    }


def test_real_route_references_are_valid():
    routes = load_access_routes(ACCESS_ROUTES_DIR)
    models = load_dataset(MODELS_DIR)

    validate_route_references(routes, models)  # must not raise


def test_real_subscription_references_are_valid():
    routes = load_access_routes(ACCESS_ROUTES_DIR)
    subscriptions = load_subscriptions(SUBSCRIPTIONS_DIR)

    validate_subscription_references(routes, subscriptions)  # must not raise


def test_free_text_fields_stay_in_english():
    # Model Compass has no i18n system -- every other dataset field
    # (dataset/models/*.yaml) is English-only, and the web UI is
    # English-only, so free-text fields here (evidence.caveat,
    # documented_exclusions) must never ship in Spanish/Spanglish
    # either. Regression for the ai-studio route's caveat, which
    # originally shipped as "Restricciones de Google One indican...".
    spanish_markers = re.compile(
        r"\b(que|el|la|los|las|una|esta|está|cuenta|requiere|indican|vinculada|"
        r"salvedad|facturado|cuotas|creditos|créditos|proyecto)\b",
        re.IGNORECASE,
    )

    routes = load_access_routes(ACCESS_ROUTES_DIR)
    for route in routes:
        assert not spanish_markers.search(route.evidence.caveat), (route.route_id, route.evidence.caveat)

    plans = load_subscriptions(SUBSCRIPTIONS_DIR)
    for plan in plans:
        for exclusion in plan.documented_exclusions:
            assert not spanish_markers.search(exclusion), (plan.plan_id, exclusion)


def test_gemini_ai_studio_route_requires_consumer_subscription():
    route = load_access_route_file(ACCESS_ROUTES_DIR / "google" / "gemini-3.1-pro-preview-ai-studio.yaml")

    [requirement] = route.eligibility.requirements
    assert requirement.kind == RequirementKind.CONSUMER_SUBSCRIPTION
    assert requirement.value == ("google-ai-pro", "google-ai-ultra-5x", "google-ai-ultra-20x")


def test_rejects_unknown_model_id(tmp_path):
    routes_dir = tmp_path / "access_routes" / "anthropic"
    routes_dir.mkdir(parents=True)
    (routes_dir / "fake-route.yaml").write_text(_MINIMAL_ROUTE.replace("REPLACE_ME", "not-a-real-model"), encoding="utf-8")

    routes = load_access_routes(tmp_path / "access_routes")
    models = load_dataset(MODELS_DIR)

    with pytest.raises(DatasetValidationError) as exc_info:
        validate_route_references(routes, models)

    assert "does not exist in dataset/models/" in str(exc_info.value)


def test_rejects_unknown_plan_id(tmp_path):
    routes_dir = tmp_path / "access_routes" / "google"
    routes_dir.mkdir(parents=True)
    (routes_dir / "fake-route.yaml").write_text(_MINIMAL_CONSUMER_SUBSCRIPTION_ROUTE, encoding="utf-8")

    routes = load_access_routes(tmp_path / "access_routes")

    with pytest.raises(DatasetValidationError) as exc_info:
        validate_subscription_references(routes, [])

    assert "unknown plan_id" in str(exc_info.value)


def test_rejects_missing_required_fields(tmp_path):
    routes_dir = tmp_path / "access_routes" / "anthropic"
    routes_dir.mkdir(parents=True)
    path = routes_dir / "incomplete.yaml"
    path.write_text("provider: Anthropic\n", encoding="utf-8")

    with pytest.raises(DatasetValidationError) as exc_info:
        load_access_route_file(path)

    assert "missing required field" in str(exc_info.value)


def test_rejects_invalid_requirement_kind(tmp_path):
    routes_dir = tmp_path / "access_routes" / "anthropic"
    routes_dir.mkdir(parents=True)
    path = routes_dir / "broken.yaml"
    path.write_text(_MINIMAL_ROUTE.replace("REPLACE_ME", "claude-opus-5").replace("api_billing_linked", "made_up_kind"), encoding="utf-8")

    with pytest.raises(DatasetValidationError) as exc_info:
        load_access_route_file(path)

    assert "invalid requirement kind" in str(exc_info.value)


def test_rejects_invalid_cloud_account_value(tmp_path):
    routes_dir = tmp_path / "access_routes" / "anthropic"
    routes_dir.mkdir(parents=True)
    path = routes_dir / "broken.yaml"
    path.write_text(
        _MINIMAL_ROUTE.replace("REPLACE_ME", "claude-opus-5").replace(
            "kind: api_billing_linked", "kind: cloud_account\n      value: digitalocean"
        ),
        encoding="utf-8",
    )

    with pytest.raises(DatasetValidationError) as exc_info:
        load_access_route_file(path)

    assert "invalid cloud_account value" in str(exc_info.value)


def test_rejects_subscription_missing_fields(tmp_path):
    subs_dir = tmp_path / "subscriptions" / "google"
    subs_dir.mkdir(parents=True)
    path = subs_dir / "incomplete.yaml"
    path.write_text("provider: Google\n", encoding="utf-8")

    with pytest.raises(DatasetValidationError) as exc_info:
        load_subscription_file(path)

    assert "missing required field" in str(exc_info.value)


def test_rejects_subscription_with_non_list_documented_exclusions(tmp_path):
    subs_dir = tmp_path / "subscriptions" / "google"
    subs_dir.mkdir(parents=True)
    path = subs_dir / "broken.yaml"
    path.write_text(_MINIMAL_SUBSCRIPTION.replace("REPLACE_ME", '"no API billing"'), encoding="utf-8")

    with pytest.raises(DatasetValidationError) as exc_info:
        load_subscription_file(path)

    assert "documented_exclusions must be a list of strings" in str(exc_info.value)


_MINIMAL_SUBSCRIPTION = """
provider: Google
plan_name: Test Plan
surface_entitlements: [playground_or_studio]
documented_exclusions: REPLACE_ME
region_scope: account_dependent
source_url: https://example.com
consulted_at: "2026-08-11"
status: confirmed
price:
  monthly_usd: 10
usage_multiplier: null
api_credits: null
"""

_MINIMAL_ROUTE = """
provider: Anthropic
model_id: REPLACE_ME
access:
  surface: direct_api
  access_method: "API key"
  capabilities: [prototype]
  guide_ref: anthropic#direct-api
eligibility:
  requirements:
    - kind: api_billing_linked
  region_scope: account_dependent
economics:
  billing_owner: Anthropic
  billing_scheme: api_token
  quota_scope: organization
  production_allowed: true
evidence:
  source_url: https://example.com
  consulted_at: "2026-08-11"
  status: confirmed
  caveat: "test fixture"
"""

_MINIMAL_CONSUMER_SUBSCRIPTION_ROUTE = """
provider: Google
model_id: gemini-2.5-pro
access:
  surface: playground_or_studio
  access_method: "Google AI Studio"
  capabilities: [prototype]
  guide_ref: google#ai-studio
eligibility:
  requirements:
    - kind: consumer_subscription
      value: [not-a-real-plan]
  region_scope: account_dependent
economics:
  billing_owner: Google
  billing_scheme: subscription_quota
  quota_scope: account
  production_allowed: false
evidence:
  source_url: https://example.com
  consulted_at: "2026-08-11"
  status: confirmed
  caveat: "test fixture"
"""
