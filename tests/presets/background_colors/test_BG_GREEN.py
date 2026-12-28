from simplibs.style.presets.background_colors import BG_GREEN


def test_the_preset_writes_its_sequence() -> None:
    assert BG_GREEN.sequence == "\033[42m"


def test_the_preset_styles_a_text() -> None:
    assert BG_GREEN("x", use_style=True) == "\033[42mx\033[0m"
    assert BG_GREEN("x", use_style=False) == "x"
