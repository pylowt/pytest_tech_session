import logging
import sys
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


class TestTmpPath:
    def test_save_report(self, tmp_path):
        output_dir = tmp_path / "reports"

        save_report(output_dir, "Total sales: 42\n")

        report = output_dir / "report.txt"
        assert report.is_file()
        assert report.read_text(encoding="utf-8") == "Total sales: 42\n"


@pytest.fixture(name="better")
def diasopfghyioapwerhjf():
    return 5


def test_better(better):
    assert better == 5


@pytest.fixture(autouse=True, scope="session")
def thing2():
    resource = Thing()  # Set up
    yield resource
    resource.destroy()


# fixtures are scoped to class or functions, other classes can have same name for fixtures


# Some inbuilt fixtures
def test_logging(caplog):
    logging.info("This is an info message")
    logging.warning("This is a warning message")
    logging.error("This is an error message")
    # "info" is not recorded by default because the default level is "warning"
    assert len(caplog.records) == 2
    assert caplog.records[0].levelname == "WARNING"
    assert caplog.records[1].levelname == "ERROR"


def test_print(capsys):
    print("This is printed to stdout")
    print("This is printed to stderr", file=sys.stderr)
    captured = capsys.readouterr()
    assert captured.out == "This is printed to stdout\n"
    assert captured.err == "This is printed to stderr\n"


def save_report(directory, content):
    directory.mkdir(parents=True, exist_ok=True)
    report = directory / "report.txt"
    report.write_text(content, encoding="utf-8")
    return report
