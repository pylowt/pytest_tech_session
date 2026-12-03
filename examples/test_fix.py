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


def test_thing_is_active(thing):
    assert thing.is_active
