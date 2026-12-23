"""RouterOS CLI command ``/cmr/alert/show-devices``.

Lists the devices on which the state alert of an alert rule is active, with a status flag for each (see the following flags). Event alerts never stay active, so they list no devices.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/alert/show-devices'
__all__ = ['show_devices']


@_command(__routeros_path__)
def show_devices(*args: _Any, on_only: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/alert/show-devices``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, on_only=on_only, **kwargs)
