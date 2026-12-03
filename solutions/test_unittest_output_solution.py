import logging

from workshop import announce_total, save_receipt


def test_configured_currency(tmp_path, monkeypatch):
    monkeypatch.setenv("CURRENCY", "EUR")
    output_dir = tmp_path / "reports"

    path = save_receipt(output_dir, 550)

    assert path.is_file()
    assert path.parent == output_dir
    assert path.read_text(encoding="utf-8") == "EUR 550p\n"


def test_default_currency(tmp_path, monkeypatch):
    monkeypatch.delenv("CURRENCY", raising=False)

    path = save_receipt(tmp_path / "reports", 550)

    assert path.read_text(encoding="utf-8") == "GBP 550p\n"


def test_logs_receipt_creation(tmp_path, caplog):
    with caplog.at_level(logging.INFO, logger="workshop"):
        save_receipt(tmp_path / "reports", 550)

    assert caplog.record_tuples == [
        ("workshop", logging.INFO, "Receipt saved")
    ]


def test_announces_total(capsys):
    announce_total(550)

    captured = capsys.readouterr()
    assert captured.out == "Total: 550p\n"
