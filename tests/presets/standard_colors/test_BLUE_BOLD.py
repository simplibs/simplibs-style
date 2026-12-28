from simplibs.style.presets.standard_colors import BLUE_BOLD


def test_the_preset_writes_its_sequence() -> None:
    assert BLUE_BOLD.sequence == "\033[34;1m"


def test_the_preset_styles_a_text() -> None:
    assert BLUE_BOLD("x", use_style=True) == "\033[34;1mx\033[0m"
    assert BLUE_BOLD("x", use_style=False) == "x"
