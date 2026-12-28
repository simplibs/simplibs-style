from simplibs.style.presets.attributes import BOLD


def test_the_preset_writes_its_sequence() -> None:
    assert BOLD.sequence == "\033[1m"


def test_the_preset_styles_a_text() -> None:
    assert BOLD("x", use_style=True) == "\033[1mx\033[0m"
    assert BOLD("x", use_style=False) == "x"
