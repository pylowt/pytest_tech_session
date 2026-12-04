import pytest

def square(num: int) -> int:
    return num ** 2

@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, 1),
        pytest.param(-1, 1, marks=pytest.mark.slow, id="negative"),
        (0, 0),
        (9, 81)
    ]
)
def test_square(n: int, expected: int) -> None:
    assert square(n) == expected


@pytest.mark.parametrize(
    "n",
    [
        'b',
        [],
    ]
)
def test_square_fails(n: int) -> None:
    with pytest.raises(Exception):
        square(n)