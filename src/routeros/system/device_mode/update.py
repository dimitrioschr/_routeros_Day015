"""RouterOS CLI command ``/system/device-mode/update``.

Starts a device-mode configuration change. The change activates after a button press or power cycle and reboots the device; if it is not confirmed within activation-timeout, it is canceled. A regular reboot also...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/device-mode/update'
__all__ = ['update']


@_command(__routeros_path__)
def update(*args: _Any, mode: _Any = None, flagged: _Any = None, flagging_enabled: _Any = None, scheduler: _Any = None, socks: _Any = None, fetch: _Any = None, pptp: _Any = None, l2tp: _Any = None, bandwidth_test: _Any = None, traffic_gen: _Any = None, sniffer: _Any = None, ipsec: _Any = None, romon: _Any = None, proxy: _Any = None, hotspot: _Any = None, smb: _Any = None, email: _Any = None, zerotier: _Any = None, container: _Any = None, install_any_version: _Any = None, partitions: _Any = None, routerboard: _Any = None, activation_timeout: _Any = None, update: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/device-mode/update``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mode=mode, flagged=flagged, flagging_enabled=flagging_enabled, scheduler=scheduler, socks=socks, fetch=fetch, pptp=pptp, l2tp=l2tp, bandwidth_test=bandwidth_test, traffic_gen=traffic_gen, sniffer=sniffer, ipsec=ipsec, romon=romon, proxy=proxy, hotspot=hotspot, smb=smb, email=email, zerotier=zerotier, container=container, install_any_version=install_any_version, partitions=partitions, routerboard=routerboard, activation_timeout=activation_timeout, update=update, **kwargs)
