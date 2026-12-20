"""RouterOS CLI menu ``/interface/ethernet/switch``.

Global parameters for CRS1xx and 2xx series switches.
"""
import importlib as _importlib

__routeros_path__ = 'interface/ethernet/switch'
__all__ = ['acl', 'add', 'comment', 'disable', 'dscp_qos_map', 'dscp_to_dscp', 'edit', 'egress_vlan_tag', 'egress_vlan_translation', 'enable', 'export', 'find', 'get', 'host', 'ingress_port_policer', 'ingress_vlan_translation', 'l3hw_settings', 'mac_based_vlan', 'move', 'multicast_fdb', 'one2one_vlan_switching', 'policer_qos_map', 'port', 'port_isolation', 'port_leakage', 'print', 'protocol_based_vlan', 'qos', 'qos_group', 'remove', 'reserved_fdb', 'reset', 'reset_counters', 'rule', 'set', 'shaper', 'stats', 'trunk', 'unicast_fdb', 'vlan']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'move', 'print', 'remove', 'reset', 'reset_counters', 'set'])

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
