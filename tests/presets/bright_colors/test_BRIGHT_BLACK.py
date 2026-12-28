from simplibs.style.presets.bright_colors import BRIGHT_BLACK


def test_the_preset_writes_its_sequence() -> None:
    assert BRIGHT_BLACK.sequence == "\033[90m"


def test_the_preset_styles_a_text() -> None:
    assert BRIGHT_BLACK("x", use_style=True) == "\033[90mx\033[0m"
    assert BRIGHT_BLACK("x", use_style=False) == "x"
