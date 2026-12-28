from simplibs.style.presets.standard_colors import BLACK_BOLD


def test_the_preset_writes_its_sequence() -> None:
    assert BLACK_BOLD.sequence == "\033[30;1m"


def test_the_preset_styles_a_text() -> None:
    assert BLACK_BOLD("x", use_style=True) == "\033[30;1mx\033[0m"
    assert BLACK_BOLD("x", use_style=False) == "x"
