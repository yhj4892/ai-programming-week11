import pytest

from fixed_logic import count_pass, find_max


def test_find_max_마지막_원소를_포함한다():
    assert find_max([70, 85, 60, 95]) == 95


def test_find_max_원래_맞던_내림차순도_유지한다():
    assert find_max([95, 85, 70, 60]) == 95


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([60, 60, 59], 2),
        ([70, 85, 95], 3),
        ([], 0),
    ],
)
def test_count_pass_경계값과_기존_동작을_검증한다(scores, expected):
    assert count_pass(scores) == expected


def test_count_pass_사용자_지정_cutoff를_사용한다():
    assert count_pass([69, 70, 71], cutoff=70) == 2
