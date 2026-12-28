from simplibs.style.presets.standard_colors import BLUE


def test_the_preset_writes_its_sequence() -> None:
    assert BLUE.sequence == "\033[34m"


def test_the_preset_styles_a_text() -> None:
    assert BLUE("x", use_style=True) == "\033[34mx\033[0m"
    assert BLUE("x", use_style=False) == "x"
