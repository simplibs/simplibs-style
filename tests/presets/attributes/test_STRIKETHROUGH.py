from simplibs.style.presets.attributes import STRIKETHROUGH


def test_the_preset_writes_its_sequence() -> None:
    assert STRIKETHROUGH.sequence == "\033[9m"


def test_the_preset_styles_a_text() -> None:
    assert STRIKETHROUGH("x", use_style=True) == "\033[9mx\033[0m"
    assert STRIKETHROUGH("x", use_style=False) == "x"
