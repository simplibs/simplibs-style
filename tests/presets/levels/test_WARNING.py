from simplibs.style.presets.levels import WARNING


def test_the_preset_writes_its_sequence() -> None:
    assert WARNING.sequence == "\033[93;1m"


def test_the_preset_styles_a_text() -> None:
    assert WARNING("x", use_style=True) == "\033[93;1mx\033[0m"
    assert WARNING("x", use_style=False) == "x"
