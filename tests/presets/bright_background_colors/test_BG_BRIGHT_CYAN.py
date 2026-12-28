from simplibs.style.presets.bright_background_colors import BG_BRIGHT_CYAN


def test_the_preset_writes_its_sequence() -> None:
    assert BG_BRIGHT_CYAN.sequence == "\033[106m"


def test_the_preset_styles_a_text() -> None:
    assert BG_BRIGHT_CYAN("x", use_style=True) == "\033[106mx\033[0m"
    assert BG_BRIGHT_CYAN("x", use_style=False) == "x"
