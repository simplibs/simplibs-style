from simplibs.style.presets.background_colors import BG_BLACK


def test_the_preset_writes_its_sequence() -> None:
    assert BG_BLACK.sequence == "\033[40m"


def test_the_preset_styles_a_text() -> None:
    assert BG_BLACK("x", use_style=True) == "\033[40mx\033[0m"
    assert BG_BLACK("x", use_style=False) == "x"
