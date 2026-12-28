from simplibs.style.presets.standard_colors import RED_BOLD


def test_the_preset_writes_its_sequence() -> None:
    assert RED_BOLD.sequence == "\033[31;1m"


def test_the_preset_styles_a_text() -> None:
    assert RED_BOLD("x", use_style=True) == "\033[31;1mx\033[0m"
    assert RED_BOLD("x", use_style=False) == "x"
