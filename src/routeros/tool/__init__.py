"""RouterOS CLI menu ``/tool``.
"""
import importlib as _importlib

__routeros_path__ = 'tool'
__all__ = ['apptraffic', 'bandwidth_server', 'bandwidth_test', 'calea', 'dns_update', 'e_mail', 'fetch', 'flood_ping', 'graphing', 'ip_scan', 'mac_scan', 'mac_server', 'mac_telnet', 'netwatch', 'ping', 'ping_speed', 'profile', 'romon', 'sms', 'sniffer', 'snmp_get', 'snmp_walk', 'speed_test', 'torch', 'traceroute', 'traffic_generator', 'traffic_monitor', 'wol']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['bandwidth_test', 'dns_update', 'fetch', 'flood_ping', 'ip_scan', 'mac_scan', 'mac_telnet', 'ping', 'ping_speed', 'profile', 'snmp_get', 'snmp_walk', 'speed_test', 'torch', 'traceroute', 'wol'])

import sys as _sys
import types as _types


class _RouterOSModule(_types.ModuleType):
    """Keep command submodules from shadowing their callable attribute."""

    def __setattr__(self, name, value):
        if name in _COMMANDS and isinstance(value, _types.ModuleType):
            if not hasattr(value, "__path__"):
                return
        super().__setattr__(name, value)


_sys.modules[__name__].__class__ = _RouterOSModule


def __getattr__(name: str):
    if name in _CHILDREN:
        module = _importlib.import_module(f"{__name__}.{name}")
        value = getattr(module, name, module)
        globals()[name] = value
        return value
    raise AttributeError(f'module {__name__!r} has no attribute {name!r}')


def __dir__():
    public = {k for k in globals() if not k.startswith('_')}
    return sorted(public | _CHILDREN)
