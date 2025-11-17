from pathlib import Path
import json
from funsteam.repository import GameRepository
from funsteam.analytics import GameAnalytics

SAMPLE = Path("data/sample20.csv")
EXPECTED = Path("tests/expected_sample.json")


def load_expected() -> dict:
    with EXPECTED.open("r", encoding="utf-8") as f:
        return json.load(f)


def test_q1_percent_free_paid():
    repo = GameRepository(SAMPLE)
    got = GameAnalytics.percent_free_paid(repo.stream())
    exp = load_expected()["q1"]
    assert got == exp


def test_q2_years_with_most_releases():
    repo = GameRepository(SAMPLE)
    got = GameAnalytics.years_with_most_releases(repo.stream())
    exp_raw = load_expected()["q2"]
    exp = (exp_raw["max_count"], exp_raw["years"])
    assert got == exp


def test_q3_free_ratio_by_platform():
    repo = GameRepository(SAMPLE)
    got = GameAnalytics.free_ratio_by_platform(repo.stream())
    exp = load_expected()["q3"]
    assert got == exp
