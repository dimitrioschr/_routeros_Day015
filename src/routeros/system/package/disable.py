"""RouterOS CLI command ``/system/package/disable``.

Schedule the package to be disabled after the next reboot. No features provided by the package will be accessible.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/package/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, version: _Any = None, build_time: _Any = None, scheduled: _Any = None, bundle: _Any = None, size: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/package/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, version=version, build_time=build_time, scheduled=scheduled, bundle=bundle, size=size, **kwargs)
