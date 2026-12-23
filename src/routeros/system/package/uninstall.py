"""RouterOS CLI command ``/system/package/uninstall``.

Schedule the package to be removed from the router. That will take place during the reboot.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/package/uninstall'
__all__ = ['uninstall']


@_command(__routeros_path__)
def uninstall(*args: _Any, name: _Any = None, version: _Any = None, build_time: _Any = None, scheduled: _Any = None, bundle: _Any = None, size: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/package/uninstall``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, version=version, build_time=build_time, scheduled=scheduled, bundle=bundle, size=size, **kwargs)
