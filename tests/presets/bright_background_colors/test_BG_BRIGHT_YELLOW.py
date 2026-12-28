from simplibs.style.presets.bright_background_colors import BG_BRIGHT_YELLOW


def test_the_preset_writes_its_sequence() -> None:
    assert BG_BRIGHT_YELLOW.sequence == "\033[103m"


def test_the_preset_styles_a_text() -> None:
    assert BG_BRIGHT_YELLOW("x", use_style=True) == "\033[103mx\033[0m"
    assert BG_BRIGHT_YELLOW("x", use_style=False) == "x"
