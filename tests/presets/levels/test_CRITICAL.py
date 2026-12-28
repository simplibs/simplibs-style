from simplibs.style.presets.levels import CRITICAL


def test_the_preset_writes_its_sequence() -> None:
    assert CRITICAL.sequence == "\033[41;97;1m"


def test_the_preset_styles_a_text() -> None:
    assert CRITICAL("x", use_style=True) == "\033[41;97;1mx\033[0m"
    assert CRITICAL("x", use_style=False) == "x"
