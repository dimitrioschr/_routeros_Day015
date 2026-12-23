"""RouterOS CLI command ``/iot/bluetooth/connections/characteristics/disable``.

Built-in ``disable`` verb for menu ``/iot/bluetooth/connections/characteristics``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/bluetooth/connections/characteristics/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, uuid: _Any = None, handle: _Any = None, service_name: _Any = None, service_uuid: _Any = None, props: _Any = None, pdev: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/bluetooth/connections/characteristics/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, uuid=uuid, handle=handle, service_name=service_name, service_uuid=service_uuid, props=props, pdev=pdev, **kwargs)
