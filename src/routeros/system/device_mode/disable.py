"""RouterOS CLI command ``/system/device-mode/disable``.

Built-in ``disable`` verb for menu ``/system/device-mode``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/device-mode/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, mode: _Any = None, allowed_versions: _Any = None, flagged: _Any = None, flagging_enabled: _Any = None, scheduler: _Any = None, socks: _Any = None, fetch: _Any = None, pptp: _Any = None, l2tp: _Any = None, bandwidth_test: _Any = None, traffic_gen: _Any = None, sniffer: _Any = None, ipsec: _Any = None, romon: _Any = None, proxy: _Any = None, hotspot: _Any = None, smb: _Any = None, email: _Any = None, zerotier: _Any = None, container: _Any = None, install_any_version: _Any = None, partitions: _Any = None, routerboard: _Any = None, attempt_count: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/device-mode/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mode=mode, allowed_versions=allowed_versions, flagged=flagged, flagging_enabled=flagging_enabled, scheduler=scheduler, socks=socks, fetch=fetch, pptp=pptp, l2tp=l2tp, bandwidth_test=bandwidth_test, traffic_gen=traffic_gen, sniffer=sniffer, ipsec=ipsec, romon=romon, proxy=proxy, hotspot=hotspot, smb=smb, email=email, zerotier=zerotier, container=container, install_any_version=install_any_version, partitions=partitions, routerboard=routerboard, attempt_count=attempt_count, **kwargs)
