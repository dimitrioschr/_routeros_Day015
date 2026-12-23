"""RouterOS CLI command ``/ip/ipsec/policy/disable``.

Built-in ``disable`` verb for menu ``/ip/ipsec/policy``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/policy/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, peer: _Any = None, tunnel: _Any = None, group: _Any = None, src_address: _Any = None, src_port: _Any = None, dst_address: _Any = None, dst_port: _Any = None, protocol: _Any = None, action: _Any = None, level: _Any = None, ipsec_protocols: _Any = None, sa_src_address: _Any = None, sa_dst_address: _Any = None, proposal: _Any = None, template: _Any = None, active_interface: _Any = None, ph2_count: _Any = None, ph2_state: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/policy/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, peer=peer, tunnel=tunnel, group=group, src_address=src_address, src_port=src_port, dst_address=dst_address, dst_port=dst_port, protocol=protocol, action=action, level=level, ipsec_protocols=ipsec_protocols, sa_src_address=sa_src_address, sa_dst_address=sa_dst_address, proposal=proposal, template=template, active_interface=active_interface, ph2_count=ph2_count, ph2_state=ph2_state, **kwargs)
