from simplibs.style.presets.standard_colors import BLACK


def test_the_preset_writes_its_sequence() -> None:
    assert BLACK.sequence == "\033[30m"


def test_the_preset_styles_a_text() -> None:
    assert BLACK("x", use_style=True) == "\033[30mx\033[0m"
    assert BLACK("x", use_style=False) == "x"
