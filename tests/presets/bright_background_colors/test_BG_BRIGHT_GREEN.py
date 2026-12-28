from simplibs.style.presets.bright_background_colors import BG_BRIGHT_GREEN


def test_the_preset_writes_its_sequence() -> None:
    assert BG_BRIGHT_GREEN.sequence == "\033[102m"


def test_the_preset_styles_a_text() -> None:
    assert BG_BRIGHT_GREEN("x", use_style=True) == "\033[102mx\033[0m"
    assert BG_BRIGHT_GREEN("x", use_style=False) == "x"
