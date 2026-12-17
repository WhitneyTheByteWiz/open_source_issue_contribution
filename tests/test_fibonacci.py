"""Tests for the Fibonacci sequence helper and CLI command."""

import pytest

from fixit.cli import main
from fixit.numbers import fibonacci_sequence


def test_fibonacci_sequence_normal_input():
    assert fibonacci_sequence(8) == [0, 1, 1, 2, 3, 5, 8, 13]


@pytest.mark.parametrize("n, expected", [(1, [0]), (2, [0, 1])])
def test_fibonacci_sequence_smallest_inputs(n, expected):
    assert fibonacci_sequence(n) == expected


def test_fibonacci_sequence_maximum_input():
    sequence = fibonacci_sequence(1000)

    assert len(sequence) == 1000
    assert sequence[:6] == [0, 1, 1, 2, 3, 5]
    assert sequence[-1] == sequence[-2] + sequence[-3]


@pytest.mark.parametrize("n", [0, -1, 1001, 1.5, True, "8", None])
def test_fibonacci_sequence_invalid_input(n):
    with pytest.raises(ValueError):
        fibonacci_sequence(n)


def test_cli_prints_space_separated_sequence(capsys):
    result = main(["fibonacci", "8"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "0 1 1 2 3 5 8 13"


def test_cli_rejects_out_of_range_input(capsys):
    result = main(["fibonacci", "0"])

    assert result == 1
    assert "between 1 and 1000" in capsys.readouterr().err
