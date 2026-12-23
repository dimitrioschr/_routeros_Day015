"""RouterOS CLI command ``/user-manager/attribute/disable``.

Built-in ``disable`` verb for menu ``/user-manager/attribute``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/attribute/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, vendor_id: _Any = None, type_id: _Any = None, value_type: _Any = None, packet_types: _Any = None, default_name: _Any = None, standard_name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/attribute/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, vendor_id=vendor_id, type_id=type_id, value_type=value_type, packet_types=packet_types, default_name=default_name, standard_name=standard_name, **kwargs)
