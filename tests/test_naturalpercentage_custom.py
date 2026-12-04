
import pytest

from humanize import naturalpercentage


def test_default_precision():
    assert naturalpercentage(0.856) == "85.6%"


def test_two_decimal_places():
    assert naturalpercentage(0.12345, 2) == "12.35%"


def test_zero_and_full_percentage():
    assert naturalpercentage(0) == "0.0%"
    assert naturalpercentage(1) == "100.0%"


def test_invalid_precision():
    with pytest.raises(ValueError):
        naturalpercentage(0.5, -1)
