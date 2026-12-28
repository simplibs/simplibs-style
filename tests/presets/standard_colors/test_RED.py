from simplibs.style.presets.standard_colors import RED


def test_the_preset_writes_its_sequence() -> None:
    assert RED.sequence == "\033[31m"


def test_the_preset_styles_a_text() -> None:
    assert RED("x", use_style=True) == "\033[31mx\033[0m"
    assert RED("x", use_style=False) == "x"
