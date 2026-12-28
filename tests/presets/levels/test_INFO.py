from simplibs.style.presets.levels import INFO


def test_the_preset_writes_its_sequence() -> None:
    assert INFO.sequence == "\033[94m"


def test_the_preset_styles_a_text() -> None:
    assert INFO("x", use_style=True) == "\033[94mx\033[0m"
    assert INFO("x", use_style=False) == "x"
