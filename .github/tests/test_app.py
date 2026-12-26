
import sys
import os

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../src")
    )
)

from app import (
    add_numbers,
    subtract_numbers,
    get_application_status
)


def test_addition():
    assert add_numbers(10, 20) == 30


def test_subtraction():
    assert subtract_numbers(20, 10) == 10


def test_application_status():
    result = get_application_status()
    assert result["status"] == "Healthy"
