from simplibs.style.presets.background_colors import BG_MAGENTA


def test_the_preset_writes_its_sequence() -> None:
    assert BG_MAGENTA.sequence == "\033[45m"


def test_the_preset_styles_a_text() -> None:
    assert BG_MAGENTA("x", use_style=True) == "\033[45mx\033[0m"
    assert BG_MAGENTA("x", use_style=False) == "x"
