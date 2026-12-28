from simplibs.style.presets.levels import DEBUG


def test_the_preset_writes_its_sequence() -> None:
    assert DEBUG.sequence == "\033[2m"


def test_the_preset_styles_a_text() -> None:
    assert DEBUG("x", use_style=True) == "\033[2mx\033[0m"
    assert DEBUG("x", use_style=False) == "x"
