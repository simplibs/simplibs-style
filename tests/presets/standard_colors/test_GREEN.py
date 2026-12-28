from simplibs.style.presets.standard_colors import GREEN


def test_the_preset_writes_its_sequence() -> None:
    assert GREEN.sequence == "\033[32m"


def test_the_preset_styles_a_text() -> None:
    assert GREEN("x", use_style=True) == "\033[32mx\033[0m"
    assert GREEN("x", use_style=False) == "x"
