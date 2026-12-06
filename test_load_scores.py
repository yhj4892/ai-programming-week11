import pytest

from load_scores import load_scores


def test_정상_파일을_읽고_잘못된_행을_기록한다():
    kept, skipped = load_scores("scores.csv")

    assert kept == [
        ("김하나", 88),
        ("최,네번", 77),
        ("김하나", 91),
        ("윤보람", 64),
        ("서한별", 95),
    ]
    assert len(skipped) == 5
    assert [item[0] for item in skipped] == [3, 4, 7, 8, 9]


def test_빈_줄은_기록하지_않고_건너뛴다():
    kept, skipped = load_scores("scores.csv")

    assert all(line_no != 10 for line_no, _, _ in skipped)
    assert len(kept) == 5


def test_이름에_쉼표가_있어도_읽는다():
    kept, _ = load_scores("scores.csv")

    assert ("최,네번", 77) in kept


def test_없는_파일이면_FileNotFoundError가_난다(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "missing.csv")


def test_헤더만_있으면_빈_결과를_돌려준다():
    kept, skipped = load_scores("empty.csv")

    assert kept == []
    assert skipped == []


@pytest.mark.parametrize(
    ("score", "is_valid"),
    [
        (-1, False),
        (0, True),
        (1, True),
        (99, True),
        (100, True),
        (101, False),
    ],
)
def test_점수_경계값(score, is_valid, tmp_path):
    path = tmp_path / "boundary.csv"
    path.write_text(f"name,score\n테스트,{score}\n", encoding="utf-8")

    kept, skipped = load_scores(path)

    assert (len(kept) == 1) is is_valid
    assert bool(skipped) is (not is_valid)


@pytest.mark.parametrize(
    ("row", "reason"),
    [
        (",90", "이름이 비어 있음"),
        ("테스트,", "점수가 비어 있음"),
        ("테스트,결석", "점수가 정수가 아님"),
        ("테스트,88,메모", "열 개수가 2가 아님"),
    ],
)
def test_잘못된_행은_이유와_함께_건너뛴다(row, reason, tmp_path):
    path = tmp_path / "invalid.csv"
    path.write_text(f"name,score\n{row}\n", encoding="utf-8")

    kept, skipped = load_scores(path)

    assert kept == []
    assert skipped == [(2, row, reason)]


def test_동일한_이름은_둘_다_유지한다(tmp_path):
    path = tmp_path / "duplicate.csv"
    path.write_text(
        "name,score\n같은이름,80\n같은이름,90\n",
        encoding="utf-8",
    )

    kept, skipped = load_scores(path)

    assert kept == [("같은이름", 80), ("같은이름", 90)]
    assert skipped == []
