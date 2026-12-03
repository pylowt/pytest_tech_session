import tempfile

import pytest


class Thing:
    def __init__(self):
        self.is_active = True
        print("setting up")

    def destroy(self):
        self.is_active = False
        print("tearing down")

#
# @pytest.fixture
# def thing():
#     resource = Thing()  # Set up
#     yield resource
#     resource.destroy()  # Tear down
#

@pytest.fixture
def temporary_dir():
    with tempfile.TemporaryDirectory() as tmpdir:
        # return tmpdir
        yield tmpdir


# def test_thing_is_active(thing, temporary_dir):
#     # print(temporary_dir)
#     assert thing.is_active

@pytest.fixture(name='better')
def diasopfghyioapwerhjf():
    return 5

def test_better(better):
    assert better == 5

@pytest.fixture(autouse=True, scope="session")
def thing2():
    resource = Thing()  # Set up
    yield resource
    resource.destroy()

# fixtures are scoped to class and other classes can have same name for fixtures