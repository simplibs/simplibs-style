from simplibs.style.presets.background_colors import BG_RED


def test_the_preset_writes_its_sequence() -> None:
    assert BG_RED.sequence == "\033[41m"


def test_the_preset_styles_a_text() -> None:
    assert BG_RED("x", use_style=True) == "\033[41mx\033[0m"
    assert BG_RED("x", use_style=False) == "x"
