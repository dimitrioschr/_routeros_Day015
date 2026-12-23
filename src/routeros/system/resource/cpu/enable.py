"""RouterOS CLI command ``/system/resource/cpu/enable``.

Built-in ``enable`` verb for menu ``/system/resource/cpu``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/resource/cpu/enable'
__all__ = ['enable']


@_command(__routeros_path__)
def enable(*args: _Any, cpu: _Any = None, load: _Any = None, irq: _Any = None, disk: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/resource/cpu/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, cpu=cpu, load=load, irq=irq, disk=disk, **kwargs)
