import sys
from collections.abc import Iterable
from re import Pattern
from types import CoroutineType
from typing import Any, Final, Literal, overload

from .pty_spawn import spawn

PY3: Final = True
basestring = str
PEXPECT_PROMPT: Final = "[PEXPECT_PROMPT>"
PEXPECT_CONTINUATION_PROMPT: Final = "[PEXPECT_PROMPT+"

class REPLWrapper:
    child: spawn[str]
    prompt: str
    continuation_prompt: str

    # With prompt_change=None, orig_prompt is later matched literally, so it can't be a pattern.
    @overload
    def __init__(
        self,
        cmd_or_spawn: str | spawn[str],
        orig_prompt: str,
        prompt_change: str | None,
        new_prompt: str = "[PEXPECT_PROMPT>",
        continuation_prompt: str = "[PEXPECT_PROMPT+",
        extra_init_cmd: str | None = None,
    ) -> None: ...
    @overload
    def __init__(
        self,
        cmd_or_spawn: str | spawn[str],
        orig_prompt: str | Pattern[str],
        prompt_change: str,
        new_prompt: str = "[PEXPECT_PROMPT>",
        continuation_prompt: str = "[PEXPECT_PROMPT+",
        extra_init_cmd: str | None = None,
    ) -> None: ...

    def set_prompt(self, orig_prompt: str | Pattern[str], prompt_change: str) -> None: ...

    @overload
    def run_command(self, command: str, timeout: float | None = -1, async_: Literal[False] = False) -> str: ...
    @overload
    def run_command(self, command: str, timeout: float | None, async_: Literal[True]) -> CoroutineType[Any, Any, str]: ...
    @overload
    def run_command(self, command: str, timeout: float | None = -1, *, async_: Literal[True]) -> CoroutineType[Any, Any, str]: ...

def python(command: str = sys.executable) -> REPLWrapper: ...
def bash(command: str = "bash") -> REPLWrapper: ...
def zsh(command: str = "zsh", args: Iterable[str] = ("--no-rcs", "-V", "+Z")) -> REPLWrapper: ...
