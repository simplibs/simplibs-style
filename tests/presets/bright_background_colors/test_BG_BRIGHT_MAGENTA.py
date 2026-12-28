from simplibs.style.presets.bright_background_colors import BG_BRIGHT_MAGENTA


def test_the_preset_writes_its_sequence() -> None:
    assert BG_BRIGHT_MAGENTA.sequence == "\033[105m"


def test_the_preset_styles_a_text() -> None:
    assert BG_BRIGHT_MAGENTA("x", use_style=True) == "\033[105mx\033[0m"
    assert BG_BRIGHT_MAGENTA("x", use_style=False) == "x"
