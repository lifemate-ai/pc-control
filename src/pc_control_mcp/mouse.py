"""Mouse control module."""

from __future__ import annotations

import pyautogui

# Disable PyAutoGUI's fail-safe (moving mouse to corner raises exception)
# Keep it enabled for safety — user can always escape by moving to corner
pyautogui.FAILSAFE = True


def click(x: int, y: int, button: str = "left", clicks: int = 1) -> None:
    """Click at the given screen coordinates.

    Args:
        x: X coordinate.
        y: Y coordinate.
        button: Mouse button ('left', 'right', 'middle').
        clicks: Number of clicks (1 for single, 2 for double).
    """
    pyautogui.click(x=x, y=y, button=button, clicks=clicks)


def move(x: int, y: int) -> None:
    """Move the mouse to the given screen coordinates.

    Args:
        x: X coordinate.
        y: Y coordinate.
    """
    pyautogui.moveTo(x=x, y=y)


def scroll(x: int, y: int, amount: int) -> None:
    """Scroll the mouse wheel at the given position.

    Args:
        x: X coordinate.
        y: Y coordinate.
        amount: Scroll amount (positive = up, negative = down).
    """
    pyautogui.moveTo(x=x, y=y)
    pyautogui.scroll(amount)


def get_position() -> tuple[int, int]:
    """Get the current mouse position.

    Returns:
        Tuple of (x, y).
    """
    pos = pyautogui.position()
    return pos.x, pos.y
