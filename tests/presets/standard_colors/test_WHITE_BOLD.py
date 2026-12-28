from simplibs.style.presets.standard_colors import WHITE_BOLD


def test_the_preset_writes_its_sequence() -> None:
    assert WHITE_BOLD.sequence == "\033[37;1m"


def test_the_preset_styles_a_text() -> None:
    assert WHITE_BOLD("x", use_style=True) == "\033[37;1mx\033[0m"
    assert WHITE_BOLD("x", use_style=False) == "x"
