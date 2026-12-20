"""RouterOS CLI menu ``/interface``.

RouterOS directory reference for /interface.
"""
import importlib as _importlib

__routeros_path__ = 'interface'
__all__ = ['_6to4', 'add', 'blink', 'bonding', 'bridge', 'comment', 'detect_internet', 'disable', 'dot1x', 'edit', 'enable', 'eoip', 'eoipv6', 'ethernet', 'export', 'find', 'get', 'gre', 'gre6', 'ipip', 'ipipv6', 'l2tp_client', 'l2tp_ether', 'l2tp_server', 'list', 'lte', 'macsec', 'macvlan', 'mesh', 'monitor_traffic', 'move', 'ovpn_client', 'ovpn_server', 'ppp_client', 'ppp_server', 'pppoe_client', 'pppoe_server', 'pptp_client', 'pptp_server', 'print', 'pwr_line', 'remove', 'reset', 'reset_counters', 'set', 'sstp_client', 'sstp_server', 'veth', 'vlan', 'vpls', 'vrrp', 'vxlan', 'w60g', 'wifi', 'wireguard', 'wireless', 'xfrm']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'blink', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'monitor_traffic', 'move', 'print', 'remove', 'reset', 'reset_counters', 'set'])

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
