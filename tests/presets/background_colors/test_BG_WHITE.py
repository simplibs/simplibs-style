from simplibs.style.presets.background_colors import BG_WHITE


def test_the_preset_writes_its_sequence() -> None:
    assert BG_WHITE.sequence == "\033[47m"


def test_the_preset_styles_a_text() -> None:
    assert BG_WHITE("x", use_style=True) == "\033[47mx\033[0m"
    assert BG_WHITE("x", use_style=False) == "x"
