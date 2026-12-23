"""RouterOS CLI command ``/routing/discourse``.

RouterOS command reference for /routing/discourse.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/discourse'
__all__ = ['discourse']


@_command(__routeros_path__)
def discourse(*args: _Any, dsts: _Any = None, select: _Any = None, chain: _Any = None, raw: _Any = None, text: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/discourse``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, dsts=dsts, select=select, chain=chain, raw=raw, text=text, **kwargs)
