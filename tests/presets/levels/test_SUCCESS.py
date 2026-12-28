from simplibs.style.presets.levels import SUCCESS


def test_the_preset_writes_its_sequence() -> None:
    assert SUCCESS.sequence == "\033[92;1m"


def test_the_preset_styles_a_text() -> None:
    assert SUCCESS("x", use_style=True) == "\033[92;1mx\033[0m"
    assert SUCCESS("x", use_style=False) == "x"
