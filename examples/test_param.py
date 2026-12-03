import pytest

def square(n: int) -> int:
    return n * n


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, 1),
        pytest.param(-1, 1, id="negative_trivial_case"),
        (0, 0),
    ]
)
def test_square(n, expected):
    assert square(n) == expected

# def test_square_negative():
#     assert square(-1) == 1
#
# def test_square_zero():
#     assert square(0) == 0