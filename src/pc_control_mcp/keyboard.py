"""Keyboard control module."""

from __future__ import annotations

import pyautogui


def type_text(text: str, interval: float = 0.05) -> None:
    """Type text character by character.

    Args:
        text: Text to type.
        interval: Seconds between each keystroke.
    """
    pyautogui.typewrite(text, interval=interval)


def press_key(key: str) -> None:
    """Press a single key.

    Args:
        key: Key name (e.g., 'enter', 'escape', 'space', 'tab',
             'up', 'down', 'left', 'right', 'f1'-'f12', etc.).
    """
    pyautogui.press(key)


def hotkey(*keys: str) -> None:
    """Press a key combination (e.g., ctrl+c, alt+f4).

    Args:
        keys: Key names to press simultaneously.
    """
    pyautogui.hotkey(*keys)
