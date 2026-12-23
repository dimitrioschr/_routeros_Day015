"""RouterOS CLI command ``/container/envs/get``.

Built-in ``get`` verb for menu ``/container/envs``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'container/envs/get'
__all__ = ['get']


@_command(__routeros_path__)
def get(*args: _Any, list: _Any = None, key: _Any = None, value: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/container/envs/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, list=list, key=key, value=value, **kwargs)
