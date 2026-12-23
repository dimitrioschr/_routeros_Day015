"""RouterOS CLI command ``/interface/wifi/cap/comment``.

Built-in ``comment`` verb for menu ``/interface/wifi/cap``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/cap/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, enabled: _Any = None, discovery_interfaces: _Any = None, certificate: _Any = None, caps_man_addresses: _Any = None, caps_man_names: _Any = None, caps_man_certificate_common_names: _Any = None, lock_to_caps_man: _Any = None, slaves_static: _Any = None, mld_static: _Any = None, slaves_datapath: _Any = None, mld_datapath: _Any = None, requested_certificate: _Any = None, locked_caps_man_common_name: _Any = None, current_caps_man_address: _Any = None, current_caps_man_identity: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/cap/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, discovery_interfaces=discovery_interfaces, certificate=certificate, caps_man_addresses=caps_man_addresses, caps_man_names=caps_man_names, caps_man_certificate_common_names=caps_man_certificate_common_names, lock_to_caps_man=lock_to_caps_man, slaves_static=slaves_static, mld_static=mld_static, slaves_datapath=slaves_datapath, mld_datapath=mld_datapath, requested_certificate=requested_certificate, locked_caps_man_common_name=locked_caps_man_common_name, current_caps_man_address=current_caps_man_address, current_caps_man_identity=current_caps_man_identity, **kwargs)
