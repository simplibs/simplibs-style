from simplibs.style.presets.levels import ERROR


def test_the_preset_writes_its_sequence() -> None:
    assert ERROR.sequence == "\033[91;1m"


def test_the_preset_styles_a_text() -> None:
    assert ERROR("x", use_style=True) == "\033[91;1mx\033[0m"
    assert ERROR("x", use_style=False) == "x"
