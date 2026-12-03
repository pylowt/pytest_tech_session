"""Exercise 5: label tests and distinguish skipping from expected failure."""

import pytest

from workshop import title_to_slug


def test_slug_replaces_spaces():
    assert title_to_slug("Hello World") == "hello-world"


def test_slug_batch():
    titles = ["Hello World", "Pytest Session", "Custom Markers"]
    assert [title_to_slug(title) for title in titles] == [
        "hello-world",
        "pytest-session",
        "custom-markers",
    ]


@pytest.mark.skip(reason="Punctuation removal is not implemented yet")
def test_slug_removes_punctuation():
    assert title_to_slug("Hello World!") == "hello-world"
