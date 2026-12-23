"""The winner's reasons/trade-offs, and the two edge cases around them."""

import pytest

from decision.domain import BudgetLevel, BudgetMode, Context, CostTier, Priority
from decision.evaluator import evaluate
from decision.explainer import NoQualifyingModelsError, explain


def test_cost_priority_explains_the_cheapest_model_and_its_weaknesses(models):
    # gpt-5-nano ($0.45 blended) was the cheapest model in the dataset and
    # is not the strongest on any quality dimension or context window.
    # Previously deepseek-v4-flash held this spot at a stale $0.42
    # blended; the 2026-08-27 catalog refresh corrected it to the
    # official peak rate ($1.76 blended, see Docs/CHANGELOG.md),
    # handing the win to gpt-5-nano. Since 2026-10-14 gpt-5-nano is
    # deprecated and never qualifies; gemini-2.5-flash-lite ($0.50) is
    # the cheapest qualifying model, with the same "wins nothing else"
    # profile. Since 2026-10-15 gemini-2.5-flash-lite is restricted;
    # claude-haiku-5-5 ($0.60, tied with gpt-6-luna and first by dataset
    # order) wins, and is not the strongest on any quality dimension or
    # context window among the qualifying pool either.
    # 2026-10-27: qwen3.7-flash ($0.03/$0.13, $0.16 blended) is cheaper
    # than both and wins; same profile (medium reasoning, high coding, no
    # best-in-pool dimension), so the assertions below still hold.
    # 2026-12-09 (Iteration #51): muse-ember-1.1 (free until 2026-12-15) is the
    # cheapest and wins; medium on every dimension, same profile. After the
    # promotion ends (2026-12-16) qwen3.7-flash wins again (Iteration #55).
    context = Context(
        use_case="High-volume low-cost bot",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.HIGH,
        priorities=(Priority.COST,),
        language="es",
    )
    candidates = evaluate(context, models)

    recommendation = explain(context, candidates)

    assert recommendation.recommended.id == "qwen3.7-flash"
    assert recommendation.cost_tier == CostTier.LOW
    assert recommendation.reasons[0] == "For High-volume low-cost bot, you ranked cost first."
    assert any("Lowest cost" in reason for reason in recommendation.reasons)
    assert any("Supports Spanish" in reason and "quality" in reason for reason in recommendation.reasons)
    assert len(recommendation.trade_offs) == 5  # every other factor, none of which it wins


def test_reasoning_priority_explains_a_model_that_dominates_most_factors(models):
    # claude-fable-5 and claude-fable-5-1 are the only models in the
    # dataset rated very_high on creative_writing (see
    # Docs/models/claude-fable-5.md / claude-fable-5-1.md), so whichever
    # of the two wins the tie-break "wins" that dimension outright, not
    # just by tie -- and both tie several other flagship models
    # (claude-opus-4-7/4-8/5, claude-sonnet-5, gemini-2.5-pro, gpt-5) on
    # reasoning/coding/instruction_following (all very_high).
    # claude-fable-5-1 wins the reasoning-priority tie-break by dataset
    # load order (see test_evaluator.py). Still neither the cheapest
    # (tied priciest in the dataset with claude-fable-5, at $10/$50
    # direct API pricing) nor the largest context window (several
    # Gemini models have a bigger one) -- same two trade-offs as every
    # prior winner of this test. budget=VERY_HIGH (not HIGH) because
    # claude-fable-5-1's $60 blended cost puts it in CostTier.VERY_HIGH
    # -- a "high" budget correctly excludes it now that CostTier is a
    # fixed price band, not a relative tercile.
    # 2026-12-22 (Iteration #58: equal scores are ordered cheapest first, then newest): with reasoning
    # alone the cheapest tied model wins, so the context is creative writing,
    # where the two Fable entries are the only very_high models; at the same
    # price the newer one, claude-fable-5-1, wins.
    context = Context(
        use_case="Complex agentic workflow",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.VERY_HIGH,
        priorities=(Priority.CREATIVE_WRITING,),
        language="es",
    )
    candidates = evaluate(context, models)

    recommendation = explain(context, candidates)

    assert recommendation.recommended.id == "claude-fable-5-1"
    assert recommendation.cost_tier == CostTier.VERY_HIGH
    assert recommendation.reasons[0] == "For Complex agentic workflow, you ranked creative writing first."
    assert any("Strongest creative writing" in reason for reason in recommendation.reasons)
    assert recommendation.trade_offs == (
        "Not the cheapest option among the qualifying alternatives",
        "Not the largest context window among the qualifying alternatives",
    )


def test_no_opening_reason_when_use_case_is_blank(models):
    context = Context(
        use_case="",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.HIGH,
        priorities=(Priority.COST,),
        language="es",
    )
    candidates = evaluate(context, models)

    recommendation = explain(context, candidates)

    assert not recommendation.reasons[0].startswith("For ")
    assert all("use case" not in reason for reason in recommendation.reasons)


def test_a_dollar_budget_is_never_said_to_be_fitted(models):
    # 2026-10-31 audit: under BudgetMode.CUSTOM nothing filters on the amount,
    # yet the cost reason said "fit your budget". Cost first makes the winner
    # the cheapest; coding first leaves cost as a plain price.
    reasons = {}
    for priorities in ((Priority.COST,), (Priority.CODING, Priority.COST)):
        context = Context("", BudgetMode.CUSTOM, None, priorities, "en")
        reasons[priorities[0]] = explain(context, evaluate(context, models)).reasons

    assert all("budget" not in reason for group in reasons.values() for reason in group)
    assert "Lowest cost among the qualifying models" in reasons[Priority.COST]
    assert any(reason.startswith("Priced at $") for reason in reasons[Priority.CODING])


def test_a_budget_tier_still_says_the_winner_fits_it(models):
    context = Context("", BudgetMode.TIER, BudgetLevel.MEDIUM, (Priority.CODING, Priority.COST), "en")

    reasons = explain(context, evaluate(context, models)).reasons

    assert any(reason.startswith("Cost fits your budget ($") for reason in reasons)


def test_raises_when_no_model_qualifies(models):
    # No model in the dataset lists this made-up language code.
    context = Context(
        use_case="Bot",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.HIGH,
        priorities=(Priority.COST,),
        language="xx",
    )
    candidates = evaluate(context, models)

    with pytest.raises(NoQualifyingModelsError):
        explain(context, candidates)
