from simplibs.style.presets.attributes import REVERSE


def test_the_preset_writes_its_sequence() -> None:
    assert REVERSE.sequence == "\033[7m"


def test_the_preset_styles_a_text() -> None:
    assert REVERSE("x", use_style=True) == "\033[7mx\033[0m"
    assert REVERSE("x", use_style=False) == "x"
