"""Prompt A-style tests: test the supplied implementation against its contract."""

import pytest

from load_scores import load_scores


def test_코드에_있는_정상_사례와_동명이인을_확인한다():
    kept, skipped = load_scores("scores.csv")

    assert len(kept) == 5
    assert ("김하나", 88) in kept
    assert ("김하나", 91) in kept
    assert skipped


def test_헤더만_있는_csv는_빈_결과다():
    assert load_scores("empty.csv") == ([], [])


def test_없는_경로는_예외를_숨기지_않는다(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "missing.csv")


@pytest.mark.parametrize(
    ("score", "expected_count"),
    [(0, 1), (100, 1), (-1, 0), (101, 0)],
)
def test_점수_허용_경계(score, expected_count, tmp_path):
    path = tmp_path / "scores.csv"
    path.write_text(f"name,score\n학생,{score}\n", encoding="utf-8")

    kept, _ = load_scores(path)

    assert len(kept) == expected_count
