from simplibs.style.presets.standard_colors import MAGENTA_BOLD


def test_the_preset_writes_its_sequence() -> None:
    assert MAGENTA_BOLD.sequence == "\033[35;1m"


def test_the_preset_styles_a_text() -> None:
    assert MAGENTA_BOLD("x", use_style=True) == "\033[35;1mx\033[0m"
    assert MAGENTA_BOLD("x", use_style=False) == "x"
