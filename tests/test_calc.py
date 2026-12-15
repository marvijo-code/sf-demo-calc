import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pytest
from calc import add, divide, median, mul, sub


def test_add():
    assert add(2, 3) == 5


def test_sub():
    assert sub(5, 2) == 3


def test_mul():
    assert mul(3, 4) == 12


def test_divide_normal():
    assert divide(10, 2) == 5


def test_divide_by_zero_gives_clear_error():
    with pytest.raises(ValueError, match="zero"):
        divide(10, 0)


def test_median_odd_count():
    assert median([3, 1, 2]) == 2
