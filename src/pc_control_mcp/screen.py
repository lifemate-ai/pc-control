"""Screen capture module."""

from __future__ import annotations

import os
import time
from datetime import datetime

import pyautogui
from PIL import Image

SCREENSHOT_DIR = os.path.join(os.environ.get("TEMP", "/tmp"), "pc-control-mcp")
FULL_QUALITY = 90


def take_screenshot(region: tuple[int, int, int, int] | None = None) -> tuple[str, int, int]:
    """Take a screenshot and save to file.

    Args:
        region: Optional (left, top, width, height) to capture a specific area.

    Returns:
        Tuple of (filepath, width, height).
    """
    img = pyautogui.screenshot(region=region)
    width, height = img.size

    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join(SCREENSHOT_DIR, f"screenshot_{ts}.jpg")
    img.save(filepath, format="JPEG", quality=FULL_QUALITY)

    return filepath, width, height


def take_screenshot_after_delay(delay: float = 0.3, **kwargs) -> tuple[str, int, int]:
    """Take a screenshot after a short delay (for UI to update after an action).

    Args:
        delay: Seconds to wait before capturing.

    Returns:
        Tuple of (filepath, width, height).
    """
    time.sleep(delay)
    return take_screenshot(**kwargs)
