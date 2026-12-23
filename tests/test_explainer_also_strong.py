"""The MAX_ALTERNATIVES cap and the also_strong_options tie-detection rules."""

from decision.domain import BudgetLevel, BudgetMode, Candidate, Context, CostTier, Priority, QualityLevel
from decision.evaluator import evaluate
from decision.explainer import explain
from decision.explainer.explainer import _also_strong_options


def test_alternatives_are_capped(models):
    context = Context(
        use_case="Bot",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.HIGH,
        priorities=(Priority.COST,),
        language="es",
    )
    candidates = evaluate(context, models)

    recommendation = explain(context, candidates)

    assert len(recommendation.alternatives) == 3
    assert recommendation.recommended.id not in {alt.model.id for alt in recommendation.alternatives}


def test_also_strong_options_is_not_capped_at_max_alternatives(models):
    # budget=high, priority=reasoning: 10 models are within 2% of
    # claude-opus-4-7's score AND pass the quality floor -- more than
    # the 3-item cap on `alternatives`. Confirms also_strong_options
    # isn't silently truncated to that cap. gpt-5-6-sol joined this set
    # in the 2026-08-27 catalog refresh: its stale $5.00/$30.00 price
    # ($35 blended, CostTier.VERY_HIGH, excluded under a "high" budget)
    # was corrected to OpenAI's live promotional price $4.00/$20.00
    # ($24 blended, CostTier.HIGH) -- see Docs/CHANGELOG.md -- which now
    # qualifies and scores close enough to also count as also-strong.
    # gemini-3.8-flash joined the same way at its 2026-09-02 admission,
    # rated very_high on reasoning like gemini-3.7-flash before it.
    # qwen3.8-max joined the same way at its 2026-09-08 admission, also
    # rated very_high on reasoning. claude-sonnet-5-5 and claude-opus-5-5
    # joined at their 2026-10-04 admission, same very_high profile as their
    # predecessors. gemini-3.7-flash and gpt-5 left it on 2026-10-14:
    # both are deprecated, so they no longer qualify. gemini-2.5-pro left
    # it on 2026-10-15: restricted (Google limits it to existing users).
    # muse-wonder-1.0 joined on 2026-10-15 (very_high reasoning, $24
    # blended, inside the high band).
    context = Context(
        use_case="Bot",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.HIGH,
        priorities=(Priority.REASONING,),
        language="es",
    )
    candidates = evaluate(context, models)

    recommendation = explain(context, candidates)

    # 2026-12-22 (Iteration #58: equal scores are ordered cheapest first, then newest): the
    # cheapest of the tied models, gemini-3.8-flash, wins instead of
    # claude-opus-4-7, which joins the set in its place.
    assert recommendation.recommended.id == "gemini-3.8-flash"
    assert len(recommendation.alternatives) == 3
    # 2026-11-10: gemini-4-carbon (very_high reasoning, introductory $2/$10)
    # joins this tie group.
    # 2026-11-20: gemini-4-hydrogen (very_high reasoning, $1.50/$7.50, score
    # 1.0 like the winner) joins it too: 15.
    # 2026-12-01..03 (Iteration #49): gpt-5-6-sol is back at $5/$30, over
    # the high band, and gemini-4-argon is deprecated, so both leave: 13.
    # 2026-12-16 (Iteration #56): gpt-6-2-sol, qwen4-max and gemini-4-neon
    # (very_high reasoning, all inside the high band) join: 16.
    # 2026-12-22 (Iteration #57): claude-opus-5-6 and claude-sonnet-5-6 join: 18.
    assert len(recommendation.also_strong_options) == 18
    assert {a.model.id for a in recommendation.also_strong_options} == {
        "claude-opus-4-7",
        "claude-opus-4-8",
        "claude-opus-5",
        "claude-opus-5-5",
        "claude-opus-5-6",
        "claude-sonnet-5",
        "claude-sonnet-5-5",
        "claude-sonnet-5-6",
        "deepseek-v4-pro",
        "gemini-3.1-pro-preview",
        "gemini-4-carbon",
        "gemini-4-hydrogen",
        "gemini-4-neon",
        "gpt-6-1-sol",
        "gpt-6-2-sol",
        "muse-wonder-1.0",
        "qwen3.8-max",
        "qwen4-max",
    }
    assert [a.rank for a in recommendation.also_strong_options] == list(range(2, 20))  # score-sorted, contiguous


def test_also_strong_options_excludes_close_score_but_unfair_quality_gap(models):
    # budget=very_high, priority=reasoning: claude-fable-5-1 wins, and
    # deepseek-v4-pro scores exactly the same (both very_high reasoning,
    # gap 0%, inside the 2% window) -- but it is rated medium on creative
    # writing against Fable's very_high, more than one tier down, so the
    # quality floor keeps it out. Re-derived 2026-10-15 from a real run:
    # the previous case (gemini-2.5-flash-lite against gpt-5-6-sol) was
    # 22% behind on score, so it never reached the floor check, and the
    # model is now restricted anyway.
    # 2026-12-22 (Iteration #58: equal scores are ordered cheapest first, then newest):
    # gemini-3.8-flash wins that context and deepseek-v4-pro has its exact
    # profile, so the case moved, found by running the engine: at a high
    # budget with cost then coding, gemini-3.8-flash wins and qwen3.7-flash
    # is 1.6% behind but medium on reasoning against very_high.
    context = Context(
        use_case="Bot",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.HIGH,
        priorities=(Priority.COST, Priority.CODING),
        language="en",
    )
    candidates = evaluate(context, models)
    scores = {c.model.id: c.score for c in candidates}

    recommendation = explain(context, candidates)

    assert recommendation.recommended.id == "gemini-3.8-flash"
    gap = (scores["gemini-3.8-flash"] - scores["qwen3.7-flash"]) / scores["gemini-3.8-flash"]
    assert 0 < gap <= 0.02  # close score: the first condition holds
    assert "qwen3.7-flash" not in {a.model.id for a in recommendation.also_strong_options}

def test_also_strong_options_includes_a_close_score_similar_quality_model(models):
    # priority_1=cost: gpt-5-nano now wins (its stale-but-still-cheapest
    # deepseek-v4-flash rival was corrected to a $1.76 blended price in
    # the 2026-08-27 catalog refresh -- see Docs/CHANGELOG.md -- pushing
    # it well outside the 2% score-closeness window). gpt-5-nano is
    # itself the weakest quality profile in the qualifying pool
    # (low/low/low/medium), so the only model close enough in
    # cost-driven score to even reach the quality-floor check is
    # gemini-2.5-flash-lite (medium/medium/low/medium) -- one tier up on
    # three dimensions, tied on the fourth, so it passes the floor and
    # qualifies. The exclusion side of this mechanism (close score, but
    # more than one tier down on quality) is covered separately by
    # test_also_strong_options_excludes_close_score_but_unfair_quality_gap.
    # Since 2026-10-14 gpt-5-nano is deprecated and never qualifies:
    # gemini-2.5-flash-lite ($0.50) won, and gpt-6-luna ($0.60, the
    # same medium/medium/low/medium profile) was the close-score,
    # similar-quality option this test is about. Since 2026-10-15
    # gemini-2.5-flash-lite is restricted: claude-haiku-5-5 and gpt-6-luna
    # tie at $0.60 (Haiku first by dataset order), and gpt-6-luna, one
    # tier below Haiku (high/high/medium/high) on every dimension, still
    # passes the quality floor as the close-score option.
    # 2026-10-27: qwen3.7-flash ($0.16 blended) is now far cheaper than
    # claude-haiku-5-5 and gpt-6-luna ($0.60), so in a cost-only context no
    # runner-up is inside the 2% window any more (also_strong_options is
    # empty). The scenario that still shows this mechanism on real data is a
    # tie on the ranked dimensions: with coding then reasoning at a
    # very_high budget, claude-fable-5-1 wins and gpt-6-1-sol ties its score
    # (both very_high on coding and reasoning, at most one tier apart on the
    # other two dimensions), so it passes the quality floor.
    # 2026-12-22 (Iteration #58: equal scores are ordered cheapest first, then newest): the cheapest
    # tied model, gemini-3.8-flash, wins; gpt-6-1-sol ties it and is at most
    # one tier apart on the others, so it is still a fair swap.
    context = Context(
        use_case="Bot",
        budget_mode=BudgetMode.TIER,
        budget=BudgetLevel.VERY_HIGH,
        priorities=(Priority.CODING, Priority.REASONING),
        language="es",
    )
    candidates = evaluate(context, models)

    recommendation = explain(context, candidates)

    also_strong_ids = {a.model.id for a in recommendation.also_strong_options}
    assert recommendation.recommended.id == "gemini-3.8-flash"
    assert "gpt-6-1-sol" in also_strong_ids


def test_also_strong_options_is_empty_when_the_runner_up_fails_both_conditions(make_model):
    # Direct unit test of _also_strong_options with synthetic models --
    # more reliable than hunting the real 26-model dataset for an empty
    # case, and pins down the exact boundary behavior. The runner-up
    # here is both >2% behind on score AND >1 tier down on every
    # quality dimension, so it must fail on the score check before the
    # quality floor is even consulted.
    winner_model = make_model("winner", quality=QualityLevel.VERY_HIGH)
    loser_model = make_model("loser", quality=QualityLevel.LOW)
    winner = Candidate(model=winner_model, score=1.0, cost_tier=CostTier.LOW)
    loser = Candidate(model=loser_model, score=0.5, cost_tier=CostTier.LOW)

    result = _also_strong_options(winner, [loser], [winner_model, loser_model])

    assert result == ()


def test_also_strong_options_score_gap_boundary_is_inclusive(make_model):
    # Exactly 2% below the winner's score, same quality profile --
    # should still qualify (the docstring says "within 2%", i.e. <=,
    # not a strict <).
    winner_model = make_model("winner", quality=QualityLevel.HIGH)
    at_boundary_model = make_model("at-boundary", quality=QualityLevel.HIGH)
    just_over_model = make_model("just-over", quality=QualityLevel.HIGH)
    winner = Candidate(model=winner_model, score=1.0, cost_tier=CostTier.LOW)
    at_boundary = Candidate(model=at_boundary_model, score=0.98, cost_tier=CostTier.LOW)  # exactly 2% gap
    just_over = Candidate(model=just_over_model, score=0.9799, cost_tier=CostTier.LOW)  # just past 2%

    result = _also_strong_options(winner, [at_boundary, just_over], [winner_model, at_boundary_model, just_over_model])

    assert {a.model.id for a in result} == {"at-boundary"}
