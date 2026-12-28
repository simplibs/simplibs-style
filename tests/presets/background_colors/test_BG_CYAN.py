from simplibs.style.presets.background_colors import BG_CYAN


def test_the_preset_writes_its_sequence() -> None:
    assert BG_CYAN.sequence == "\033[46m"


def test_the_preset_styles_a_text() -> None:
    assert BG_CYAN("x", use_style=True) == "\033[46mx\033[0m"
    assert BG_CYAN("x", use_style=False) == "x"
