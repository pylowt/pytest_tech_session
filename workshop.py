"""Small application functions used by the pytest refactoring exercises."""

import logging
import os
from pathlib import Path

logger = logging.getLogger(__name__)


def save_receipt(directory: Path, total_pence: int) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    currency = os.getenv("CURRENCY", "GBP")
    path = directory / "receipt.txt"
    path.write_text(f"{currency} {total_pence}p\n", encoding="utf-8")
    logger.info("Receipt saved")
    return path


def announce_total(total_pence: int) -> None:
    print(f"Total: {total_pence}p")


def title_to_slug(title: str) -> str:
    return title.lower().replace(" ", "-")
