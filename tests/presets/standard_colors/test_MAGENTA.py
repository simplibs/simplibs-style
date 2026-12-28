from simplibs.style.presets.standard_colors import MAGENTA


def test_the_preset_writes_its_sequence() -> None:
    assert MAGENTA.sequence == "\033[35m"


def test_the_preset_styles_a_text() -> None:
    assert MAGENTA("x", use_style=True) == "\033[35mx\033[0m"
    assert MAGENTA("x", use_style=False) == "x"
