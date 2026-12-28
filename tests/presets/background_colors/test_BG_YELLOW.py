from simplibs.style.presets.background_colors import BG_YELLOW


def test_the_preset_writes_its_sequence() -> None:
    assert BG_YELLOW.sequence == "\033[43m"


def test_the_preset_styles_a_text() -> None:
    assert BG_YELLOW("x", use_style=True) == "\033[43mx\033[0m"
    assert BG_YELLOW("x", use_style=False) == "x"
