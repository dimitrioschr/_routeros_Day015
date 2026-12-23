"""RouterOS CLI command ``/cmr/layout/node/disable``.

Built-in ``disable`` verb for menu ``/cmr/layout/node``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/layout/node/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, layout: _Any = None, device: _Any = None, target_layout: _Any = None, x: _Any = None, y: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/layout/node/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, layout=layout, device=device, target_layout=target_layout, x=x, y=y, **kwargs)
