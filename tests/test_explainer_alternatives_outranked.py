"""Alternatives' standout reasons, excluded models, and the outranked group."""

from decision.domain import BudgetLevel, BudgetMode, Context, Priority
from decision.evaluator import evaluate
from decision.explainer import explain


def test_alternatives_get_honest_standout_reasons_or_none(models):
    # Winner is gpt-5-nano ($0.45 blended). After 2026-10-07 admissions,
    # alternatives by cost: gemini-2.5-flash-lite (0.50), gpt-6-luna
    # (0.60), gpt-5-6-luna (1.40). The two Luna models stand out on
    # context window (1.05M vs nano's 400K). gemini-2.5-flash-lite may
    # or may not get a standout line depending on tie-break detail —
    # assert the Luna context-window reasons that are stable.
    # 2026-10-08: claude-haiku-5-5 (0.60 blended, <=100k-token tier)
    # takes gpt-5-6-luna's alternative slot; it stands out on creative
    # writing / instruction following, not context window.
    # 2026-10-14: gpt-5-nano is deprecated and never qualifies, so
    # gemini-2.5-flash-lite wins and gpt-5-6-luna is back as the third
    # alternative, standing out on context window like gpt-6-luna.
    # 2026-10-15: gemini-2.5-flash-lite is restricted. claude-haiku-5-5
    # wins (tied with gpt-6-luna at $0.60, first by dataset order), and
    # the alternatives are gpt-6-luna, gpt-5-6-luna (both standing out on
    # context window) and deepseek-v4-flash ($1.50), which stands out on
    # creative writing.
    # 2026-10-15: qwen3.8-flash ($0.62 blended) takes deepseek-v4-flash's
    # slot; it stands out on creative writing and instruction following.
    # 2026-10-27: qwen3.7-flash ($0.16 blended) is the new winner. The
    # alternatives are claude-haiku-5-5 and gpt-6-luna (tied at $0.60) and
    # qwen3.8-flash; gpt-5-6-luna drops out of the top 3. Against the new
    # winner (medium on every quality dimension except coding) claude-haiku-5-5
    # and qwen3.8-flash stand out on instruction following, and gpt-6-luna on
    # context window (1.05M vs 1M).
    context = Context(
        use_case="Bot",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.MEDIUM,
        priorities=(Priority.COST,),
        language="es",
    )
    candidates = evaluate(context, models)

    recommendation = explain(context, candidates)
    by_id = {alt.model.id: alt for alt in recommendation.alternatives}

    # 2026-11-10: muse-ember-1.0 ($0.60 blended, medium on every quality
    # dimension) takes the third alternative. It has no standout, so its
    # reasons stay empty. qwen3.8-flash drops to the outranked group.
    # 2026-12-09 (Iteration #51): muse-ember-1.1, free until 2026-12-15, wins.
    # qwen3.7-flash is the first alternative (nothing to stand out on),
    # then qwen4-35b-a3b and claude-haiku-5-5, both standing out on
    # instruction following. gpt-6-luna and muse-ember-1.0 drop to outranked.
    # 2026-12-16 (Iteration #55): the free price ended, so qwen3.7-flash wins
    # and muse-ember-1.1 ($0.42 blended) is the first alternative, with nothing
    # to stand out on.
    # 2026-12-22 (Iteration #58: equal scores are ordered cheapest first, then newest): muse-ember-1.0
    # (released 2026-11-09) is the newest of the three at $0.60 and takes the
    # third slot from claude-haiku-5-5; it has nothing to stand out on either.
    assert recommendation.recommended.id == "qwen3.7-flash"
    assert [alt.model.id for alt in recommendation.alternatives] == [
        "muse-ember-1.1",
        "qwen4-35b-a3b",
        "muse-ember-1.0",
    ]
    assert by_id["muse-ember-1.1"].reasons == ()
    assert any("instruction following" in reason for reason in by_id["qwen4-35b-a3b"].reasons)
    assert by_id["muse-ember-1.0"].reasons == ()


def test_excluded_models_carry_their_disqualification_reasons(models):
    # Only mistral-large-3 and qwen3.8-max (admitted 2026-09-08, first
    # Alibaba Cloud entry) support "ko" -- none of the other 31 models
    # list it either, since every curated language list in this dataset
    # was inherited from a same-provider sibling, none of which support
    # "ko" (see Docs/models/*.md), including deepseek-v4-pro (inherits
    # deepseek-v4-flash's curated language list), the six candidates
    # admitted 2026-08-10 (each inherits its nearest same-provider
    # sibling's curated list), gemini-3.7-flash (admitted 2026-08-13,
    # inherits gemini-3.6-flash's curated list), claude-fable-5-1
    # (admitted 2026-09-01, inherits claude-fable-5's curated list),
    # gemini-3.8-flash (admitted 2026-09-02, inherits gemini-3.7-flash's
    # curated list), gpt-6-astra (admitted 2026-09-04, inherits
    # gpt-5-6-sol's curated list), and claude-sonnet-5-5/claude-opus-5-5
    # (admitted 2026-10-04, inherit their predecessors' curated lists),
    # claude-haiku-5-5 (admitted 2026-10-08, same curated Claude list),
    # and gemini-4-argon (admitted 2026-10-14, same curated Gemini list). qwen3.8-max is a new provider with no
    # sibling to inherit from -- its language list is independently
    # curated (Docs/models/qwen3.8-max.md), and happens to include "ko".
    # 2026-10-15: qwen3.8-flash and qwen3.7-plus reuse that Qwen list, so
    # qwen3.8-flash ($0.62 blended) now wins; muse-wonder-1.0 and
    # muse-spark-1.3 (curated Meta list, no "ko") join the excluded.
    # 2026-10-27: qwen3.7-flash reuses the same Qwen list (it includes "ko")
    # and, at $0.16 blended, becomes the winner with qwen3.8-flash as the
    # first alternative; gpt-6-1-terra (curated OpenAI list, no "ko") joins
    # the excluded: 5 qualify (was 4) and 40 are excluded (was 39).
    context = Context(
        use_case="Korean support assistant",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.HIGH,
        priorities=(Priority.COST,),
        language="ko",
    )
    candidates = evaluate(context, models)

    recommendation = explain(context, candidates)

    assert recommendation.recommended.id == "qwen3.7-flash"
    # 2026-11-06: mistral-large-3 is deprecated and no longer an alternative.
    # 2026-11-19: mistral-large-4 qualifies for "ko" and takes the third slot from qwen3.8-max.
    # 2026-12-09: qwen4-35b-a3b ($0.42 blended, the same curated Qwen list with
    # "ko") takes the first slot; mistral-large-4 drops out of the top 3.
    assert [alt.model.id for alt in recommendation.alternatives] == ["qwen4-35b-a3b", "qwen3.8-flash", "qwen3.7-plus"]
    # 2026-11-20: gemini-4-hydrogen joins the excluded (curated Gemini list, no "ko").
    # 2026-11-30 and 2026-12-01: claude-sonnet-4-5, gemini-2.5-pro and
    # gemini-2.5-flash shut down and left the dataset (Iterations #48 and #49);
    # 2026-12-11: so did gpt-5, gpt-5-mini and gpt-5-nano (Iteration #52), and
    # 2026-12-15: gemini-4-argon (Iteration #54).
    assert {excl.model.id for excl in recommendation.excluded} == {
        "gemini-4-hydrogen",
        "claude-opus-5-6",  # 2026-12-22: curated Claude list, no "ko"
        "claude-sonnet-5-6",  # 2026-12-22: curated Claude list, no "ko"
        "gpt-6-2-sol",  # 2026-12-16: curated OpenAI list, no "ko"
        "gemini-4-neon",  # 2026-12-16: curated Gemini list, no "ko"
        "gpt-6-3-astra",  # 2026-12-12: curated OpenAI list, no "ko"
        "mistral-large-3",
        "gemini-2.5-flash-lite",
        "gemini-3.1-flash-lite",
        "gemini-3.5-flash",
        "gpt-5-6-sol",
        "gpt-5-6-terra",
        "gpt-5-6-luna",
        "claude-sonnet-5",
        "deepseek-v4-flash",
        "deepseek-v4-pro",
        "claude-opus-5",
        "claude-opus-5-5",
        "claude-sonnet-5-5",
        "claude-opus-4-5",
        "gpt-4o",
        "claude-haiku-4-5",
        "claude-haiku-5-5",
        "gemini-3.6-flash",
        "gemini-3.5-flash-lite",
        "claude-opus-4-8",
        "claude-opus-4-7",
        "claude-opus-4-6",
        "claude-sonnet-4-6",
        "claude-fable-5",
        "claude-fable-5-1",
        "gemini-3.1-pro-preview",
        "gemini-3.7-flash",
        "gemini-3.8-flash",
        "gpt-6-astra",
        "gpt-6-1-sol",
        "gpt-6-1-terra",
        "gpt-6-luna",
        "muse-wonder-1.0",
        "muse-spark-1.3",
        "claude-fable-5-2",
        "gemini-4-carbon",
        "muse-ember-1.0",
        "muse-ember-1.1",  # 2026-12-09: curated Meta list, no "ko"
    }
    # mistral-large-3 supports Korean and is excluded only because it is
    # deprecated (2026-11-06). Every other exclusion in this context is
    # the missing language.
    by_reason = {excl.model.id: excl.reasons for excl in recommendation.excluded}
    # 2026-11-19: the reason now carries its retirement date and replacement.
    assert by_reason["mistral-large-3"] == (
        "deprecated by its provider (shuts down 2027-04-30; replacement: mistral-large-4)",
    )
    assert all(
        any("language" in reason for reason in reasons)
        for model_id, reasons in by_reason.items()
        if model_id != "mistral-large-3"
    )


def test_total_qualifying_and_alternative_ranks(models):
    # 32 models total, all support "es", budget=HIGH is a fixed <=$30
    # cost tier (SCHEMA.md's Cost section) -- it excludes claude-fable-5
    # and claude-fable-5-1 ($60 blended each), so 30 qualify. gpt-5-6-sol
    # used to be excluded too at its stale $35 blended price; the
    # 2026-08-27 catalog refresh corrected it to OpenAI's live
    # promotional price ($24 blended, see Docs/CHANGELOG.md), which now
    # qualifies. Alternatives are the winner's (gpt-5-nano's) immediate
    # runners-up (rank starts at 2, since the winner is implicitly rank
    # 1); neither gpt-5-6-sol's $24 blended cost, gemini-3.8-flash's
    # $4.50 blended cost, nor qwen3.8-max's $4.00 blended cost (admitted
    # 2026-09-08) is cheap enough to displace any of the top-3
    # alternatives here. Since 2026-10-14 the 7 deprecated models
    # (lifecycle.status) never qualify either: 39 - 3 - 7 = 29, and
    # gemini-2.5-flash-lite replaces gpt-5-nano as the winner. Since
    # 2026-10-15 the 3 restricted Gemini 2.5 models don't qualify either:
    # 29 - 3 = 26, and claude-haiku-5-5 wins. The four 2026-10-15
    # admissions all qualify: 26 + 4 = 30. The two 2026-10-27 admissions
    # (qwen3.7-flash, gpt-6-1-terra) qualify too: 30 + 2 = 32, and
    # qwen3.7-flash wins.
    context = Context(
        use_case="High-volume low-cost bot",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.HIGH,
        priorities=(Priority.COST,),
        language="es",
    )
    candidates = evaluate(context, models)

    recommendation = explain(context, candidates)

    # 2026-11-10: 48 models. claude-fable-5-2 joins the very_high cost tier
    # (4). gemini-4-carbon and muse-ember-1.0 qualify. 48 - 4 - 10
    # deprecated - 1 restricted = 33.
    # 2026-11-19: mistral-large-4 qualifies too (blended $2.80, the medium tier): 34.
    # 2026-11-20: gemini-4-hydrogen qualifies (blended $9.00, the high tier): 35.
    # 2026-11-24: claude-opus-4-5 is deprecated and stops qualifying: 34.
    # 2026-12-01..03 (Iteration #49): gpt-5-6-sol is back at $35 blended,
    # over the high tier, and gemini-4-argon is deprecated: 32.
    # 2026-12-09 (Iteration #51): qwen4-35b-a3b and muse-ember-1.1 qualify: 34.
    # 2026-12-16 (Iteration #56): gpt-6-2-sol, qwen4-max and gemini-4-neon qualify: 37.
    # 2026-12-22 (Iteration #57): claude-opus-5-6 and claude-sonnet-5-6 qualify: 39.
    assert recommendation.total_qualifying == 39
    assert [alt.rank for alt in recommendation.alternatives] == [2, 3, 4]


def test_outranked_models_get_ranked_and_include_priority_dimensions(models):
    # Same context as above (39 qualifying, see
    # test_total_qualifying_and_alternative_ranks). Since 2026-10-27 the
    # winner is qwen3.7-flash and the top-3 alternatives are
    # claude-haiku-5-5, gpt-6-luna and muse-ember-1.0, which leaves
    # qwen3.8-flash as the first model past them (rank 5 of 33).
    # 2026-12-09 (Iteration #51): muse-ember-1.1 (free until 2026-12-15) wins,
    # qwen3.7-flash, qwen4-35b-a3b and claude-haiku-5-5 are the alternatives,
    # and gpt-6-luna is the first model past them (rank 5 of 34).
    # 2026-12-16 (Iteration #55): the free price ended; qwen3.7-flash and
    # muse-ember-1.1 swap places and gpt-6-luna keeps its rank.
    # 2026-12-22 (Iteration #58: equal scores are ordered cheapest first, then newest): muse-ember-1.0 is
    # the third alternative, and claude-haiku-5-5, the next newest at $0.60,
    # is the first model past them.
    # Unlike the winner's trade_offs, its reasons include "Not the
    # cheapest option" even though COST is the prioritized dimension,
    # because there's no positive "reasons" line for it to contradict;
    # omitting the cost gap would hide the actual reason it lost, per
    # _dimension_gaps' docstring.
    context = Context(
        use_case="High-volume low-cost bot",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.HIGH,
        priorities=(Priority.COST,),
        language="es",
    )
    candidates = evaluate(context, models)

    recommendation = explain(context, candidates)

    assert len(recommendation.outranked) == 35  # 39 - winner - 3 alternatives
    assert [o.rank for o in recommendation.outranked] == list(range(5, 40))

    first = recommendation.outranked[0]
    assert first.model.id == "claude-haiku-5-5"
    assert any("Not the cheapest" in reason for reason in first.reasons)


def test_outranked_reasons_put_the_users_actual_priority_first(models):
    # With priority=CODING instead of COST, claude-haiku-4-5 (which has
    # a real coding gap, unlike most outranked models under this
    # priority) should show "Not the strongest coding" first, not
    # buried where cost would normally sort in the canonical dimension
    # order (cost, then quality dimensions, then context window).
    context = Context(
        use_case="x",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.HIGH,
        priorities=(Priority.CODING,),
        language="es",
    )
    candidates = evaluate(context, models)

    recommendation = explain(context, candidates)
    by_id = {o.model.id: o for o in recommendation.outranked}

    assert by_id["claude-haiku-4-5"].reasons[0] == "Not the strongest coding among the qualifying alternatives"
