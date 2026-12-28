from simplibs.style.presets.bright_background_colors import BG_BRIGHT_BLACK


def test_the_preset_writes_its_sequence() -> None:
    assert BG_BRIGHT_BLACK.sequence == "\033[100m"


def test_the_preset_styles_a_text() -> None:
    assert BG_BRIGHT_BLACK("x", use_style=True) == "\033[100mx\033[0m"
    assert BG_BRIGHT_BLACK("x", use_style=False) == "x"
