from simplibs.style.presets.standard_colors import CYAN_BOLD


def test_the_preset_writes_its_sequence() -> None:
    assert CYAN_BOLD.sequence == "\033[36;1m"


def test_the_preset_styles_a_text() -> None:
    assert CYAN_BOLD("x", use_style=True) == "\033[36;1mx\033[0m"
    assert CYAN_BOLD("x", use_style=False) == "x"
