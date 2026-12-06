"""Expected-failure checks showing that the supplied logic has two known bugs."""

import pytest

from bug3_logic import count_pass, find_max


@pytest.mark.xfail(strict=True, reason="find_max does not inspect the final item")
def test_최댓값은_마지막_원소까지_확인해야_한다():
    assert find_max([70, 85, 60, 95]) == 95


@pytest.mark.xfail(strict=True, reason="cutoff itself must count as a pass")
def test_cutoff_점도_합격으로_세어야_한다():
    assert count_pass([60, 60, 59]) == 2
