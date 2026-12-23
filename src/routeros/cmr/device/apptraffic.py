"""RouterOS CLI command ``/cmr/device/apptraffic``.

Application traffic monitor for the selected devices.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/device/apptraffic'
__all__ = ['apptraffic']


@_command(__routeros_path__)
def apptraffic(*args: _Any, labels: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/device/apptraffic``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, labels=labels, **kwargs)
