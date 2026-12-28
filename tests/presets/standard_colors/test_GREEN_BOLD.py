from simplibs.style.presets.standard_colors import GREEN_BOLD


def test_the_preset_writes_its_sequence() -> None:
    assert GREEN_BOLD.sequence == "\033[32;1m"


def test_the_preset_styles_a_text() -> None:
    assert GREEN_BOLD("x", use_style=True) == "\033[32;1mx\033[0m"
    assert GREEN_BOLD("x", use_style=False) == "x"
