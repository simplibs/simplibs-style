from simplibs.style.presets.bright_background_colors import BG_BRIGHT_BLUE


def test_the_preset_writes_its_sequence() -> None:
    assert BG_BRIGHT_BLUE.sequence == "\033[104m"


def test_the_preset_styles_a_text() -> None:
    assert BG_BRIGHT_BLUE("x", use_style=True) == "\033[104mx\033[0m"
    assert BG_BRIGHT_BLUE("x", use_style=False) == "x"
