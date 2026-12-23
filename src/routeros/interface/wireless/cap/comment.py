"""RouterOS CLI command ``/interface/wireless/cap/comment``.

Built-in ``comment`` verb for menu ``/interface/wireless/cap``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/cap/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, enabled: _Any = None, interfaces: _Any = None, certificate: _Any = None, lock_to_caps_man: _Any = None, discovery_interfaces: _Any = None, caps_man_addresses: _Any = None, caps_man_names: _Any = None, caps_man_certificate_common_names: _Any = None, bridge: _Any = None, static_virtual: _Any = None, requested_certificate: _Any = None, locked_caps_man_common_name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/cap/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, interfaces=interfaces, certificate=certificate, lock_to_caps_man=lock_to_caps_man, discovery_interfaces=discovery_interfaces, caps_man_addresses=caps_man_addresses, caps_man_names=caps_man_names, caps_man_certificate_common_names=caps_man_certificate_common_names, bridge=bridge, static_virtual=static_virtual, requested_certificate=requested_certificate, locked_caps_man_common_name=locked_caps_man_common_name, **kwargs)
