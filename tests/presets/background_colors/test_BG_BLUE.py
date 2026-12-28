from simplibs.style.presets.background_colors import BG_BLUE


def test_the_preset_writes_its_sequence() -> None:
    assert BG_BLUE.sequence == "\033[44m"


def test_the_preset_styles_a_text() -> None:
    assert BG_BLUE("x", use_style=True) == "\033[44mx\033[0m"
    assert BG_BLUE("x", use_style=False) == "x"
