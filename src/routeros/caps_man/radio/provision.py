"""RouterOS CLI command ``/caps-man/radio/provision``.

RouterOS command reference for /caps-man/radio/provision.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/radio/provision'
__all__ = ['provision']


@_command(__routeros_path__)
def provision(*args: _Any, radio_mac: _Any = None, remote_cap_name: _Any = None, remote_cap_identity: _Any = None, interface: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/radio/provision``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, radio_mac=radio_mac, remote_cap_name=remote_cap_name, remote_cap_identity=remote_cap_identity, interface=interface, **kwargs)
