from simplibs.style.presets.attributes import DIM


def test_the_preset_writes_its_sequence() -> None:
    assert DIM.sequence == "\033[2m"


def test_the_preset_styles_a_text() -> None:
    assert DIM("x", use_style=True) == "\033[2mx\033[0m"
    assert DIM("x", use_style=False) == "x"
