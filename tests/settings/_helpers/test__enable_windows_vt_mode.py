import ctypes
import sys

import pytest
# Outers
from simplibs.style.settings._helpers._enable_windows_vt_mode import _enable_windows_vt_mode


class FakeFunction:
    """A library function: remembers its calls and answers with a given value."""

    def __init__(self, answer) -> None:
        self.calls: list[tuple] = []
        self._answer = answer

    def __call__(self, *args):
        self.calls.append(args)
        return self._answer(*args)


class FakeKernel32:
    def __init__(self, *, is_console: bool, mode: int, accepts: bool) -> None:
        def read_mode(handle, pointer) -> int:
            pointer._obj.value = mode
            return int(is_console)

        self.GetStdHandle = FakeFunction(lambda number: 7)
        self.GetConsoleMode = FakeFunction(read_mode)
        self.SetConsoleMode = FakeFunction(lambda handle, new: int(accepts))


def test_other_systems_need_nothing(monkeypatch) -> None:
    monkeypatch.setattr(sys, "platform", "linux")

    assert _enable_windows_vt_mode() is True


@pytest.mark.parametrize(
    "is_console, mode, accepts, expected, switched",
    [
        pytest.param(False, 0, True, False, False, id="not-a-console"),
        pytest.param(True, 0x0007, False, True, False, id="already-on"),
        pytest.param(True, 0x0003, True, True, True, id="switched-on"),
        pytest.param(True, 0x0003, False, False, True, id="refused"),
    ],
)
def test_windows_console(monkeypatch, is_console, mode, accepts, expected, switched) -> None:
    kernel32 = FakeKernel32(is_console=is_console, mode=mode, accepts=accepts)
    monkeypatch.setattr(sys, "platform", "win32")
    monkeypatch.setattr(ctypes, "WinDLL", lambda name: kernel32, raising=False)

    assert _enable_windows_vt_mode() is expected
    assert [args[1] for args in kernel32.SetConsoleMode.calls] == ([mode | 0x0004] if switched else [])
