"""RouterOS CLI command ``/ip/cloud/advanced/edit``.

Built-in ``edit`` verb for menu ``/ip/cloud/advanced``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/cloud/advanced/edit'
__all__ = ['edit']


@_command(__routeros_path__)
def edit(*args: _Any, use_local_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/cloud/advanced/edit``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, use_local_address=use_local_address, **kwargs)
