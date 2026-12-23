"""RouterOS CLI command ``/ppp/aaa/disable``.

Built-in ``disable`` verb for menu ``/ppp/aaa``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ppp/aaa/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, use_radius: _Any = None, accounting: _Any = None, use_circuit_id_in_nas_port_id: _Any = None, interim_update: _Any = None, enable_ipv6_accounting: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ppp/aaa/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, use_radius=use_radius, accounting=accounting, use_circuit_id_in_nas_port_id=use_circuit_id_in_nas_port_id, interim_update=interim_update, enable_ipv6_accounting=enable_ipv6_accounting, **kwargs)
