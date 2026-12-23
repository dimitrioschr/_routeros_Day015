"""RouterOS CLI command ``/system/resource/monitor``.

RouterOS command reference for /system/resource/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/resource/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, cpu_used: _Any = None, cpu_used_per_core: _Any = None, free_memory: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/resource/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, cpu_used=cpu_used, cpu_used_per_core=cpu_used_per_core, free_memory=free_memory, **kwargs)
