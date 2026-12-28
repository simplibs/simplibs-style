from simplibs.style.presets.standard_colors import WHITE


def test_the_preset_writes_its_sequence() -> None:
    assert WHITE.sequence == "\033[37m"


def test_the_preset_styles_a_text() -> None:
    assert WHITE("x", use_style=True) == "\033[37mx\033[0m"
    assert WHITE("x", use_style=False) == "x"
