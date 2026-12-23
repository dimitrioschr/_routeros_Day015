"""RouterOS CLI command ``/interface/mesh/comment``.

Built-in ``comment`` verb for menu ``/interface/mesh``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/mesh/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, mtu: _Any = None, arp: _Any = None, arp_timeout: _Any = None, auto_mac: _Any = None, admin_mac: _Any = None, mesh_portal: _Any = None, hwmp_default_hoplimit: _Any = None, hwmp_preq_waiting_time: _Any = None, hwmp_preq_retries: _Any = None, hwmp_preq_destination_only: _Any = None, hwmp_preq_reply_and_forward: _Any = None, hwmp_prep_lifetime: _Any = None, hwmp_rann_interval: _Any = None, hwmp_rann_propagation_delay: _Any = None, hwmp_rann_lifetime: _Any = None, reoptimize_paths: _Any = None, mac_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/mesh/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, arp=arp, arp_timeout=arp_timeout, auto_mac=auto_mac, admin_mac=admin_mac, mesh_portal=mesh_portal, hwmp_default_hoplimit=hwmp_default_hoplimit, hwmp_preq_waiting_time=hwmp_preq_waiting_time, hwmp_preq_retries=hwmp_preq_retries, hwmp_preq_destination_only=hwmp_preq_destination_only, hwmp_preq_reply_and_forward=hwmp_preq_reply_and_forward, hwmp_prep_lifetime=hwmp_prep_lifetime, hwmp_rann_interval=hwmp_rann_interval, hwmp_rann_propagation_delay=hwmp_rann_propagation_delay, hwmp_rann_lifetime=hwmp_rann_lifetime, reoptimize_paths=reoptimize_paths, mac_address=mac_address, **kwargs)
