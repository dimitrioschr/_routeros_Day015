"""RouterOS CLI command ``/ip/dhcp-server/network/comment``.

Built-in ``comment`` verb for menu ``/ip/dhcp-server/network``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dhcp-server/network/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, address: _Any = None, gateway: _Any = None, netmask: _Any = None, dns_server: _Any = None, dns_none: _Any = None, wins_server: _Any = None, ntp_server: _Any = None, ntp_none: _Any = None, caps_manager: _Any = None, domain: _Any = None, next_server: _Any = None, boot_file_name: _Any = None, dhcp_option: _Any = None, dhcp_option_set: _Any = None, cmr_none: _Any = None, cmr_server: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dhcp-server/network/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, gateway=gateway, netmask=netmask, dns_server=dns_server, dns_none=dns_none, wins_server=wins_server, ntp_server=ntp_server, ntp_none=ntp_none, caps_manager=caps_manager, domain=domain, next_server=next_server, boot_file_name=boot_file_name, dhcp_option=dhcp_option, dhcp_option_set=dhcp_option_set, cmr_none=cmr_none, cmr_server=cmr_server, **kwargs)
