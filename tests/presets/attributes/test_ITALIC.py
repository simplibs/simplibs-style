from simplibs.style.presets.attributes import ITALIC


def test_the_preset_writes_its_sequence() -> None:
    assert ITALIC.sequence == "\033[3m"


def test_the_preset_styles_a_text() -> None:
    assert ITALIC("x", use_style=True) == "\033[3mx\033[0m"
    assert ITALIC("x", use_style=False) == "x"
