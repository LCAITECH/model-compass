import pytest

from conftest import DATASET_DIR
from decision.domain import AIModel, License, QualityLevel
from decision.loader import load_dataset, load_model_file

EXPECTED_IDS = {
    "claude-sonnet-5",
    "deepseek-v4-flash",
    "mistral-large-3",
    "mistral-large-4",
    "claude-opus-5",
    "gpt-4o",
    "claude-haiku-4-5",
    "gemini-3.6-flash",
    "gemini-3.7-flash",
    "gemini-3.5-flash-lite",
    "claude-opus-4-8",
    "claude-opus-4-7",
    "claude-opus-4-6",
    "claude-sonnet-4-6",
    "claude-fable-5",
    "claude-fable-5-1",
    "gemini-3.8-flash",
    "gemini-3.1-pro-preview",
    "deepseek-v4-pro",
    "gemini-2.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash",
    "gpt-5-6-sol",
    "claude-opus-4-5",
    "gpt-6-astra",
    "gpt-6-3-astra",
    "qwen3.8-max",
    "qwen4-35b-a3b",
    "muse-ember-1.1",
    "claude-sonnet-5-5",
    "claude-opus-5-5",
    "gpt-6-1-sol",
    "gpt-6-1-terra",
    "gpt-6-luna",
    "gpt-5-6-terra",
    "gpt-5-6-luna",
    "claude-haiku-5-5",
    "muse-wonder-1.0",
    "muse-spark-1.3",
    "qwen3.8-flash",
    "qwen3.7-plus",
    "qwen3.7-flash",
    "claude-fable-5-2",
    "gemini-4-carbon",
    "muse-ember-1.0",
    "gemini-4-hydrogen",
    "gpt-6-2-sol",
    "qwen4-max",
    "gemini-4-neon",
    "claude-opus-5-6",
    "claude-sonnet-5-6",
}


def test_loads_all_real_models():
    models = load_dataset(DATASET_DIR)

    assert len(models) == 51  # +claude-opus-5-6, claude-sonnet-5-6 (bot, 2026-12-22); +gpt-6-2-sol, qwen4-max, gemini-4-neon (2026-12-16); -gemini-4-argon (shut down 2026-12-15); +gpt-6-3-astra (2026-12-12); +qwen4-35b-a3b, muse-ember-1.1 (2026-12-09); +muse-wonder-1.0, muse-spark-1.3, qwen3.8-flash, qwen3.7-plus (2026-10-15); +qwen3.7-flash (2026-10-22); +gpt-6-1-terra (2026-10-27); +claude-fable-5-2, gemini-4-carbon, muse-ember-1.0 (2026-11-10); +mistral-large-4 (2026-11-03); +gemini-4-hydrogen (2026-11-20); -claude-sonnet-4-5 (shut down 2026-11-30); -gemini-2.5-pro, gemini-2.5-flash (shut down 2026-12-01); -gpt-5, gpt-5-mini, gpt-5-nano (shut down 2026-12-11)
    assert all(isinstance(model, AIModel) for model in models)
    assert {model.id for model in models} == EXPECTED_IDS


def test_claude_sonnet_5_fields_round_trip():
    model = load_model_file(DATASET_DIR / "claude-sonnet-5.yaml")

    assert model.provider == "Anthropic"
    assert model.license == License.PROPRIETARY
    assert model.quality.reasoning == QualityLevel.VERY_HIGH
    assert model.operational.context_window == 1_000_000
    assert model.cost.input_per_million == 2.00
    assert model.access.has_free_access is False


def test_gemini_2_5_flash_lite_has_free_access():
    # Was gemini-2.5-flash until it shut down on 2026-12-01; Flash-Lite is
    # the Gemini 2.5 entry still in the dataset with a free API tier.
    model = load_model_file(DATASET_DIR / "gemini-2.5-flash-lite.yaml")

    assert model.access.has_free_access is True


def test_gemini_3_8_flash_has_free_access():
    model = load_model_file(DATASET_DIR / "gemini-3.8-flash.yaml")

    assert model.access.has_free_access is True


def test_gemini_3_6_flash_has_introductory_price_reversion():
    model = load_model_file(DATASET_DIR / "gemini-3.6-flash.yaml")

    assert model.cost.input_per_million == 0.75
    assert model.cost.effective_until == "2026-12-31"
    assert model.cost.reverts_to.input_per_million == 1.50
    assert model.cost.reverts_to.output_per_million == 7.50


def test_claude_sonnet_5_has_no_price_reversion():
    # Most models never had an introductory price -- both fields
    # should stay None rather than defaulting to something fabricated.
    model = load_model_file(DATASET_DIR / "claude-sonnet-5.yaml")

    assert model.cost.effective_until is None
    assert model.cost.reverts_to is None


@pytest.mark.parametrize("model_id", sorted(EXPECTED_IDS))
def test_language_quality_mirrors_languages(model_id):
    model = load_model_file(DATASET_DIR / f"{model_id}.yaml")

    assert set(model.languages) == set(model.language_quality.keys())

