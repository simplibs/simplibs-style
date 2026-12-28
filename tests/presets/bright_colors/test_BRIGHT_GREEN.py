from simplibs.style.presets.bright_colors import BRIGHT_GREEN


def test_the_preset_writes_its_sequence() -> None:
    assert BRIGHT_GREEN.sequence == "\033[92m"


def test_the_preset_styles_a_text() -> None:
    assert BRIGHT_GREEN("x", use_style=True) == "\033[92mx\033[0m"
    assert BRIGHT_GREEN("x", use_style=False) == "x"
