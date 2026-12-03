import tempfile

import pytest


class Thing:
    def __init__(self):
        self.is_active = True

    def destroy(self):
        self.is_active = False


@pytest.fixture
def thing():
    resource = Thing()  # Set up
    yield resource
    resource.destroy()  # Tear down


def test_thing_is_active(thing, temporary_dir):
    print(temporary_dir)
    assert thing.is_active



@pytest.fixture
def temporary_dir():
    with tempfile.TemporaryDirectory() as tmpdir:
        # return tmpdir
        yield tmpdir
