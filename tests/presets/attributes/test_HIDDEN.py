from simplibs.style.presets.attributes import HIDDEN


def test_the_preset_writes_its_sequence() -> None:
    assert HIDDEN.sequence == "\033[8m"


def test_the_preset_styles_a_text() -> None:
    assert HIDDEN("x", use_style=True) == "\033[8mx\033[0m"
    assert HIDDEN("x", use_style=False) == "x"
