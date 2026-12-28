from simplibs.style.presets.bright_background_colors import BG_BRIGHT_RED


def test_the_preset_writes_its_sequence() -> None:
    assert BG_BRIGHT_RED.sequence == "\033[101m"


def test_the_preset_styles_a_text() -> None:
    assert BG_BRIGHT_RED("x", use_style=True) == "\033[101mx\033[0m"
    assert BG_BRIGHT_RED("x", use_style=False) == "x"
