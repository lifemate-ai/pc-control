"""Computer Use MCP Server — screenshot, mouse, and keyboard control for Windows."""

from __future__ import annotations

import logging

from mcp.server.fastmcp import FastMCP, Image

from . import keyboard as kb
from . import mouse
from . import screen

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

mcp = FastMCP("computer-use")


@mcp.tool()
def screenshot(
    region_left: int | None = None,
    region_top: int | None = None,
    region_width: int | None = None,
    region_height: int | None = None,
) -> Image:
    """Take a screenshot of the screen. Use this to see what's on the display.

    Args:
        region_left: Optional left coordinate for partial capture.
        region_top: Optional top coordinate for partial capture.
        region_width: Optional width for partial capture.
        region_height: Optional height for partial capture.

    Returns:
        The screenshot as an image.
    """
    region = None
    if all(v is not None for v in [region_left, region_top, region_width, region_height]):
        region = (region_left, region_top, region_width, region_height)

    filepath, w, h = screen.take_screenshot(region=region)
    logger.info("Screenshot taken: %dx%d -> %s", w, h, filepath)

    return Image(path=filepath)


@mcp.tool()
def click(
    x: int,
    y: int,
    button: str = "left",
    double_click: bool = False,
) -> Image:
    """Click at a screen position. Returns a screenshot after clicking.

    Args:
        x: X coordinate to click.
        y: Y coordinate to click.
        button: Mouse button — 'left', 'right', or 'middle'.
        double_click: If true, double-click instead of single click.

    Returns:
        A screenshot after clicking.
    """
    clicks = 2 if double_click else 1
    mouse.click(x=x, y=y, button=button, clicks=clicks)
    action = "Double-clicked" if double_click else "Clicked"
    logger.info("%s at (%d, %d) with %s button", action, x, y, button)

    filepath, w, h = screen.take_screenshot_after_delay()
    return Image(path=filepath)


@mcp.tool()
def type_text(
    text: str,
) -> Image:
    """Type text using the keyboard. Returns a screenshot after typing.

    Args:
        text: The text to type.

    Returns:
        A screenshot after typing.
    """
    kb.type_text(text)
    logger.info("Typed text: %s", text[:50])

    filepath, w, h = screen.take_screenshot_after_delay()
    return Image(path=filepath)


@mcp.tool()
def key_press(
    key: str,
) -> Image:
    """Press a key or key combination. Returns a screenshot after pressing.

    For single keys: 'enter', 'escape', 'space', 'tab', 'up', 'down', 'left', 'right',
    'backspace', 'delete', 'f1'-'f12', etc.

    For key combinations, use '+' separator: 'ctrl+c', 'alt+f4', 'ctrl+shift+s', etc.

    Args:
        key: Key name or combination (e.g., 'enter', 'ctrl+c', 'alt+tab').

    Returns:
        A screenshot after pressing.
    """
    if "+" in key:
        keys = [k.strip() for k in key.split("+")]
        kb.hotkey(*keys)
        logger.info("Pressed hotkey: %s", key)
    else:
        kb.press_key(key)
        logger.info("Pressed key: %s", key)

    filepath, w, h = screen.take_screenshot_after_delay()
    return Image(path=filepath)


@mcp.tool()
def click_with_delay(
    x: int,
    y: int,
    delay: float = 1.0,
    button: str = "left",
    double_click: bool = False,
) -> Image:
    """Click at a screen position and wait before taking a screenshot.

    Use this when UI needs time to update after clicking (e.g., text animations
    in visual novels). The delay lets the animation finish before capturing.

    Args:
        x: X coordinate to click.
        y: Y coordinate to click.
        delay: Seconds to wait before taking the screenshot (default: 1.0).
        button: Mouse button — 'left', 'right', or 'middle'.
        double_click: If true, double-click instead of single click.

    Returns:
        A screenshot after the delay.
    """
    clicks = 2 if double_click else 1
    mouse.click(x=x, y=y, button=button, clicks=clicks)
    action = "Double-clicked" if double_click else "Clicked"
    logger.info("%s at (%d, %d) with %s button, delay=%.1fs", action, x, y, button, delay)

    filepath, w, h = screen.take_screenshot_after_delay(delay=delay)
    return Image(path=filepath)


@mcp.tool()
def mouse_move(
    x: int,
    y: int,
) -> Image:
    """Move the mouse cursor to a screen position. Returns a screenshot after moving.

    Args:
        x: X coordinate to move to.
        y: Y coordinate to move to.

    Returns:
        A screenshot after moving.
    """
    mouse.move(x=x, y=y)
    logger.info("Moved mouse to (%d, %d)", x, y)

    filepath, w, h = screen.take_screenshot_after_delay()
    return Image(path=filepath)


@mcp.tool()
def scroll(
    x: int,
    y: int,
    amount: int,
) -> Image:
    """Scroll the mouse wheel at a screen position. Returns a screenshot after scrolling.

    Args:
        x: X coordinate to scroll at.
        y: Y coordinate to scroll at.
        amount: Scroll amount (positive = up, negative = down).

    Returns:
        A screenshot after scrolling.
    """
    mouse.scroll(x=x, y=y, amount=amount)
    direction = "up" if amount > 0 else "down"
    logger.info("Scrolled %s by %d at (%d, %d)", direction, abs(amount), x, y)

    filepath, w, h = screen.take_screenshot_after_delay()
    return Image(path=filepath)


@mcp.tool()
def get_screen_size() -> str:
    """Get the screen resolution.

    Returns:
        Screen width and height.
    """
    import pyautogui

    w, h = pyautogui.size()
    return f"Screen size: {w}x{h}"


@mcp.tool()
def get_mouse_position() -> str:
    """Get the current mouse cursor position.

    Returns:
        Current x, y coordinates.
    """
    x, y = mouse.get_position()
    return f"Mouse position: ({x}, {y})"


def main():
    """Run the MCP server."""
    logger.info("Starting Computer Use MCP server")
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
