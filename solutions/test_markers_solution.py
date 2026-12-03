import pytest

from workshop import title_to_slug


@pytest.mark.smoke
def test_slug_replaces_spaces():
    assert title_to_slug("Hello World") == "hello-world"


@pytest.mark.slow
def test_slug_batch():
    titles = ["Hello World", "Pytest Session", "Custom Markers"]
    assert [title_to_slug(title) for title in titles] == [
        "hello-world",
        "pytest-session",
        "custom-markers",
    ]


@pytest.mark.xfail(
    reason="Punctuation removal is not implemented yet",
    strict=True,
    raises=AssertionError,
)
def test_slug_removes_punctuation():
    assert title_to_slug("Hello World!") == "hello-world"
