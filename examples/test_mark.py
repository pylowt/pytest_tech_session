import time

import pytest

def title_to_slug(title):
    return title.lower().replace(' ', '-')


@pytest.mark.oops
def test_slug_replaces_spaces():
    time.sleep(1)
    assert title_to_slug('hello world') == 'hello-world'


@pytest.mark.integration
class TestMark:
    def test_slug_replaces_spaces(self):
        assert title_to_slug('hello world') == 'hello-world'

    def test_title_replaces_spaces(self):
        assert title_to_slug('hello world') == 'hello-world'