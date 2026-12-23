"""RouterOS CLI command ``/ip/upnp/disable``.

Built-in ``disable`` verb for menu ``/ip/upnp``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/upnp/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, enabled: _Any = None, allow_disable_external_interface: _Any = None, show_dummy_rule: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/upnp/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, allow_disable_external_interface=allow_disable_external_interface, show_dummy_rule=show_dummy_rule, **kwargs)
