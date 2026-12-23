"""RouterOS CLI command ``/system/resource/cpu/comment``.

Built-in ``comment`` verb for menu ``/system/resource/cpu``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/resource/cpu/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, cpu: _Any = None, load: _Any = None, irq: _Any = None, disk: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/resource/cpu/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, cpu=cpu, load=load, irq=irq, disk=disk, **kwargs)
