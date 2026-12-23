"""RouterOS CLI command ``/interface/lte/at-chat``.

RouterOS command reference for /interface/lte/at-chat.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/lte/at-chat'
__all__ = ['at_chat']


@_command(__routeros_path__)
def at_chat(*args: _Any, input: _Any = None, wait: _Any = None, output: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/lte/at-chat``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, input=input, wait=wait, output=output, **kwargs)
