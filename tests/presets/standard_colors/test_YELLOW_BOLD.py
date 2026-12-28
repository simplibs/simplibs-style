from simplibs.style.presets.standard_colors import YELLOW_BOLD


def test_the_preset_writes_its_sequence() -> None:
    assert YELLOW_BOLD.sequence == "\033[33;1m"


def test_the_preset_styles_a_text() -> None:
    assert YELLOW_BOLD("x", use_style=True) == "\033[33;1mx\033[0m"
    assert YELLOW_BOLD("x", use_style=False) == "x"
