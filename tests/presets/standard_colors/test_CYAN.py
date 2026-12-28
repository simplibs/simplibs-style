from simplibs.style.presets.standard_colors import CYAN


def test_the_preset_writes_its_sequence() -> None:
    assert CYAN.sequence == "\033[36m"


def test_the_preset_styles_a_text() -> None:
    assert CYAN("x", use_style=True) == "\033[36mx\033[0m"
    assert CYAN("x", use_style=False) == "x"
