"""What renders below the recommendation: also-strong-options/alternatives
dedup, and access route rows."""

from conftest import visible_html


def test_recommend_shows_also_strong_options_when_practically_tied(client):
    # Customer support, reasoning#1/coding#2, budget=low: deepseek-v4-flash
    # and mistral-large-3 are an exact score tie (0.6667 == 0.6667).
    # Previously this scenario used deepseek-v4-pro/creative_writing --
    # the 2026-08-27 catalog refresh corrected deepseek-v4-pro's stale
    # price, pushing its $5.28 blended cost out of the "low" budget
    # tier entirely (see Docs/CHANGELOG.md), so it no longer qualifies
    # here. deepseek-v4-flash wins this pair's deterministic
    # alphabetical tie-break. 2026-11-06: mistral-large-3 is deprecated, so
    # the tie is among the models that still qualify; Claude Haiku 5.5 wins
    # and DeepSeek V4.1 Flash is an also-strong option.
    response = client.post(
        "/recommend",
        data={
            "use_case": "Customer support",
            "language": "en",
            "budget": "low",
            "priority_1": "reasoning",
            "priority_2": "coding",
        },
    )

    assert response.status_code == 200
    assert "Claude Haiku 5.5" in response.text
    assert "Also strong options" in response.text
    assert "DeepSeek V4.1 Flash" in response.text
    assert "practically tied" in response.text.lower()


def test_also_strong_options_are_not_duplicated_in_the_alternatives_section(client):
    # Same scenario as above. DeepSeek V4.1 Flash is an also-strong option
    # and must not be repeated in the plain "Alternatives" section. The
    # hidden decision-graph list is already stripped by visible_html.
    response = client.post(
        "/recommend",
        data={
            "use_case": "Customer support",
            "language": "en",
            "budget": "low",
            "priority_1": "reasoning",
            "priority_2": "coding",
        },
    )

    assert visible_html(response.text).count("DeepSeek V4.1 Flash") == 1


def test_alternatives_section_is_omitted_when_every_alternative_is_also_strong(client):
    # 2026-10-27: the old context (budget=medium, creative_writing then
    # instruction_following) stopped working when gpt-6-1-terra, rated high
    # on all four dimensions, became the outright winner there with no
    # also-strong options. The mechanism is shown now by budget=low with
    # coding as the priority: claude-haiku-5-5 wins and its top-3
    # alternatives (deepseek-v4-flash, mistral-large-3, qwen3.7-flash) are all
    # also-strong (5 also-strong in total), so they exhaust the "alternatives"
    # slots entirely and the plain "Alternatives" section should not render at
    # all -- nothing left to show there once the also-strong ones are excluded.
    response = client.post(
        "/recommend",
        data={
            "use_case": "Customer support",
            "language": "en",
            "budget": "low",
            "priority_1": "coding",
        },
    )

    assert response.status_code == 200
    assert "Claude Haiku 5.5" in response.text
    assert "Also strong options" in response.text
    assert "<h2 class=\"eyebrow section-eyebrow\">" not in response.text  # the "Alternatives" heading markup


def test_recommend_omits_also_strong_options_when_the_winner_is_unmatched(client):
    # budget=low, reasoning#1/instruction_following#2: mistral-large-3
    # wins outright, no exact or practical tie -- no also-strong-options
    # card, and the ordinary "Alternatives" section (unfiltered) should
    # render. This scenario has already been replaced twice by new
    # admissions turning the previous winner into a tie: first
    # claude-fable-5-1 (2026-09-01) tied claude-fable-5 on
    # creative_writing/instruction_following, then gemini-3.8-flash
    # (2026-09-02) tied gemini-3.7-flash on reasoning/cost. mistral-large-3
    # has no same-family sibling in this dataset, so it's a more durable
    # pick for "outright winner" going forward. 2026-10-08: claude-haiku-5-5
    # ($0.60 blended, same reasoning/instruction_following as mistral-large-3)
    # turned that into a practical tie too, so priority_2 is now cost:
    # claude-haiku-5-5 wins outright, no also-strong card. 2026-10-15:
    # qwen3.8-flash ($0.62 blended, same ratings) tied it as well, so the
    # 2026-11-10: cost then context window now ties GPT-6 Luna with Muse
    # Ember. The unmatched case, found by running the engine, is context
    # window then cost: GPT-6 Luna still wins on its 1.05M window, and
    # Muse Ember is an ordinary alternative. 2026-12-16 (Iteration #55):
    # Muse Ember 1.1's standard price ties it with GPT-6 Luna there, so the
    # case moves to creative writing then reasoning at a medium budget, where
    # no price counts: GPT-6.1 Terra scores 0.67 and the next model 0.56.
    response = client.post(
        "/recommend",
        data={
            "use_case": "Customer support",
            "language": "en",
            "budget": "medium",
            "priority_1": "creative_writing",
            "priority_2": "reasoning",
        },
    )

    assert response.status_code == 200
    assert "GPT-6.1 Terra</h1>" in response.text
    assert "Also strong options" not in response.text
    assert '<h2 class="eyebrow section-eyebrow">' in response.text  # the "Alternatives" heading markup
    assert "Gemini 3.8 Flash" in visible_html(response.text)  # a real, unfiltered alternative


def _also_strong_sentence(client, params) -> str:
    html = " ".join(client.get("/recommend", params=params).text.split())
    start = html.index("Also strong options")
    return html[start:html.index("</p>", start)]


def test_the_tie_break_is_named_only_for_an_exact_tie(client):
    # 2026-10-31 audit: the card always said the winner was first "because of a
    # deterministic tie-break, not because it scored higher", even when it had
    # scored higher. Reasoning only, budget=low: claude-haiku-5-5 and all its
    # also-strong options score exactly the same.
    # 2026-12-22 (Iteration #58: equal scores are ordered cheapest first, then newest): qwen4-35b-a3b,
    # the cheapest of them, is first, and the card says how ties are ordered.
    sentence = _also_strong_sentence(client, {"language": "en", "budget": "low", "priority_1": "reasoning"})

    assert "4 other qualifying models scored within 2% of Qwen4-35B-A3B" in sentence
    assert "did not score higher: equal scores are listed cheapest first" in sentence


def test_a_winner_that_scored_higher_is_not_called_a_tie_break(client):
    # 2026-12-09 (Iteration #51): the old context (reasoning then cost, budget=low,
    # English) now has qwen4-35b-a3b as an outright winner with no also-strong
    # options. Found by running the engine over the catalog: in Japanese (a
    # language muse-ember-1.1's free introductory price cannot affect),
    # reasoning then context window at a low budget gives gpt-6-luna one
    # also-strong option that it beats by less than 2%.
    sentence = _also_strong_sentence(
        client, {"language": "ja", "budget": "low", "priority_1": "reasoning", "priority_2": "context_window"}
    )

    assert "GPT-6 Luna is listed first because it scored slightly higher, by less than 2%." in sentence
    assert "tie-break" not in sentence


def test_a_mixed_group_says_which_option_is_an_exact_tie(client):
    # Context window only, budget=low. 2026-11-06 re-run: with Mistral Large 3
    # deprecated, one other qualifying model remains and the scores are an
    # exact tie, so the card names the tie-break and not a mixed group.
    sentence = _also_strong_sentence(client, {"language": "en", "budget": "low", "priority_1": "context_window"})

    # 2026-12-22 (Iteration #58: equal scores are ordered cheapest first, then newest): GPT-6 Luna
    # ($0.60) and GPT-5.6 Luna ($1.40) tie, and the cheaper one is first.
    assert "1 other qualifying model scored within 2% of GPT-6 Luna" in sentence
    assert "did not score higher: equal scores are listed cheapest first" in sentence


def test_access_route_rows_link_to_the_curated_guide_and_flag_non_production_routes(client):
    # budget=low, instruction_following -> claude-haiku-5-5 wins (re-derived
    # 2026-10-27 from a real run: with cost first, qwen3.7-flash now wins,
    # and it has a direct-API route only; before that this test used
    # cost-first, and 2026-10-15 replaced gemini-2.5-pro, which is
    # restricted and lost its AI Studio route). Haiku 5.5 has both kinds of
    # route: direct-api (production_allowed=true) and the Claude
    # subscription (production_allowed=false). Each row must link to
    # access.guide_ref (the curated Docs/access-guides/ section), never
    # bare evidence, and the subscription row must warn it isn't for
    # production use.
    # 2026-12-22 (Iteration #58: equal scores are ordered cheapest first, then newest): claude-haiku-5-5
    # no longer wins anywhere (cheaper models tie it). claude-fable-5-1 wins
    # creative writing at a very_high budget and has both kinds of route.
    response = client.post(
        "/recommend",
        data={"use_case": "", "language": "en", "budget": "very_high", "priority_1": "creative_writing"},
    )

    assert response.status_code == 200
    assert "Claude Fable 5.1" in response.text
    assert "How to access" in response.text
    assert "Docs/access-guides/anthropic.md#anthropicdirect-api" in response.text
    assert "Docs/access-guides/anthropic.md#anthropicclaude-subscription" in response.text
    assert "Not allowed for production use per official docs." in response.text
    # Free-text dataset fields render in English (no i18n system; an
    # earlier route caveat once shipped in Spanish).
    assert "Included in Claude Max and Claude Ultra only" in response.text


def test_a_practically_tied_option_states_how_much_dearer_it_is(client):
    # 2026-11-01: with Cost first and a dollar budget, Claude Haiku 5.5
    # ($0.10/$0.50) is within 2% of Qwen3.7-Flash ($0.03/$0.13) because a $60
    # model stretches the cost scale. The tie stays (the owner kept the linear
    # scale); the card now says the real price multiple, input and output apart.
    # 2026-12-09 (Iteration #51): in English the winner is now muse-ember-1.1,
    # free through 2026-12-15, and a $0 price has no multiple to state
    # (price_ratio returns None), so the case is shown in Japanese, where Muse
    # Ember is not offered and Qwen3.7-Flash is still the winner.
    html = " ".join(client.get(
        "/recommend", params={"language": "ja", "priority_1": "cost", "budget_mode": "custom", "monthly_budget_usd": "50"}
    ).text.split())

    assert "$0.10 / $0.50 per 1M tokens (3.3× / 3.8× Qwen3.7-Flash's)" in html


def test_access_rows_say_what_fits_the_stated_use(client):
    # 2026-11-01: the winner's Claude subscription route gets the notes for
    # using it yourself, agent work and intensive use. Since 2026-12-22 the
    # winner is claude-fable-5-1 (see the access-route test above).
    html = " ".join(client.get("/recommend", params={
        "language": "en", "budget": "very_high", "priority_1": "creative_writing",
        "use_mode": "manual", "workload_type": "agentic", "intensity": "intensive",
    }).text.split())

    assert "Fits using it yourself: the provider&#39;s own apps, signed in with your plan." in html
    assert "This route doesn&#39;t document automated use, which batch and agent workloads rely on." in html
    assert "mind the plan&#39;s limit: its provider doesn&#39;t publish it in tokens." in html
