"""RouterOS CLI command ``/console/inspect``.

RouterOS command reference for /console/inspect.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'console/inspect'
__all__ = ['inspect']


@_command(__routeros_path__)
def inspect(*args: _Any, request: _Any = None, path: _Any = None, input: _Any = None, type: _Any = None, name: _Any = None, node_type: _Any = None, completion: _Any = None, style: _Any = None, offset: _Any = None, preference: _Any = None, show: _Any = None, highlight: _Any = None, symbol: _Any = None, symbol_type: _Any = None, nested: _Any = None, nonorm: _Any = None, text: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/console/inspect``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, request=request, path=path, input=input, type=type, name=name, node_type=node_type, completion=completion, style=style, offset=offset, preference=preference, show=show, highlight=highlight, symbol=symbol, symbol_type=symbol_type, nested=nested, nonorm=nonorm, text=text, **kwargs)
