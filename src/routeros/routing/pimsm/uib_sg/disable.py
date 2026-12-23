"""RouterOS CLI command ``/routing/pimsm/uib-sg/disable``.

Built-in ``disable`` verb for menu ``/routing/pimsm/uib-sg``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/pimsm/uib-sg/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, instance: _Any = None, group: _Any = None, source: _Any = None, rpf: _Any = None, register: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/pimsm/uib-sg/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, group=group, source=source, rpf=rpf, register=register, **kwargs)
