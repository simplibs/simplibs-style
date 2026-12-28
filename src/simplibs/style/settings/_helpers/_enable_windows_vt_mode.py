import sys


_STD_OUTPUT_HANDLE = -11
_ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004


def _enable_windows_vt_mode() -> bool:
    """Make sure the Windows console understands ANSI escape sequences.

    Returns:
        True on other systems, and on Windows when the console already has
        virtual terminal processing or it could be switched on; False when the
        output handle is not a console or the console refuses.
    """

    # 1. Other systems need no preparation
    if sys.platform != "win32":
        return True

    # 2. Imported here, so other systems never load it
    import ctypes
    from ctypes import wintypes

    # 3. Declare the signatures, so a handle is not cut to 32 bits
    kernel32 = ctypes.WinDLL("kernel32")
    kernel32.GetStdHandle.argtypes = (wintypes.DWORD,)
    kernel32.GetStdHandle.restype = wintypes.HANDLE
    kernel32.GetConsoleMode.argtypes = (wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD))
    kernel32.SetConsoleMode.argtypes = (wintypes.HANDLE, wintypes.DWORD)

    # 4. Read the current mode; this fails for anything that is not a console
    handle = kernel32.GetStdHandle(_STD_OUTPUT_HANDLE)
    mode = wintypes.DWORD()
    if not kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
        return False

    # 5. Nothing to do when it is already on
    if mode.value & _ENABLE_VIRTUAL_TERMINAL_PROCESSING:
        return True

    # 6. Switch it on and report whether the console accepted it
    return bool(kernel32.SetConsoleMode(handle, mode.value | _ENABLE_VIRTUAL_TERMINAL_PROCESSING))


_DESIGN_NOTES = """
# _enable_windows_vt_mode — Old Consoles Need to Be Asked

## Purpose
The classic Windows console (`conhost`) prints escape codes as visible text
until virtual terminal processing is switched on. Windows Terminal has it on.

## A Side Effect, On Purpose
This changes a setting of the console, the only place where the library does.
The flag only adds the reading of escape sequences and is left on.

## One Handle Is Enough
`stdout` and `stderr` of one console usually share a screen buffer, and the
mode belongs to the buffer.

## Failure Means Plain Text
A console that cannot show styles gets none, instead of garbage.
"""
