from simplibs.style.presets.attributes import BLINK


def test_the_preset_writes_its_sequence() -> None:
    assert BLINK.sequence == "\033[5m"


def test_the_preset_styles_a_text() -> None:
    assert BLINK("x", use_style=True) == "\033[5mx\033[0m"
    assert BLINK("x", use_style=False) == "x"
