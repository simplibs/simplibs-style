from simplibs.style.presets.bright_background_colors import BG_BRIGHT_WHITE


def test_the_preset_writes_its_sequence() -> None:
    assert BG_BRIGHT_WHITE.sequence == "\033[107m"


def test_the_preset_styles_a_text() -> None:
    assert BG_BRIGHT_WHITE("x", use_style=True) == "\033[107mx\033[0m"
    assert BG_BRIGHT_WHITE("x", use_style=False) == "x"
