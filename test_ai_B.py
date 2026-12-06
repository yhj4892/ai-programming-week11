"""Prompt B-style tests: derive expectations from the documented specification."""

import pytest

from load_scores import load_scores


def test_명세대로_유효한_행만_남기고_건너뛴_행을_기록한다(tmp_path):
    path = tmp_path / "spec.csv"
    path.write_text(
        "name,score\n"
        "학생,80\n"
        ",90\n"
        "학생,결석\n"
        "학생,101\n"
        "두번째,0\n",
        encoding="utf-8",
    )

    kept, skipped = load_scores(path)

    assert kept == [("학생", 80), ("두번째", 0)]
    assert [line_no for line_no, _, _ in skipped] == [3, 4, 5]


def test_빈_줄은_skipped에_포함하지_않는다(tmp_path):
    path = tmp_path / "blank.csv"
    path.write_text("name,score\n\n학생,80\n", encoding="utf-8")

    kept, skipped = load_scores(path)

    assert kept == [("학생", 80)]
    assert skipped == []


def test_파일이_없으면_FileNotFoundError를_그대로_전달한다(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "absent.csv")


@pytest.mark.parametrize(
    ("score", "is_valid"),
    [(0, True), (100, True), (-1, False), (101, False)],
)
def test_명세의_점수_범위(score, is_valid, tmp_path):
    path = tmp_path / "range.csv"
    path.write_text(f"name,score\n학생,{score}\n", encoding="utf-8")

    kept, skipped = load_scores(path)

    assert (len(kept) == 1) is is_valid
    assert bool(skipped) is (not is_valid)


def test_동명이인도_삭제하지_않고_유지한다(tmp_path):
    path = tmp_path / "names.csv"
    path.write_text("name,score\n같은이름,70\n같은이름,90\n", encoding="utf-8")

    kept, skipped = load_scores(path)

    assert kept == [("같은이름", 70), ("같은이름", 90)]
    assert skipped == []
