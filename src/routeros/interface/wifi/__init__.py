"""RouterOS CLI menu ``/interface/wifi``.

Wi-Fi interfaces: one interface per radio (the master) and virtual interfaces on top of it. Settings come from the profiles the interface uses (configuration, security, channel and others) or from inline parameters...
"""
import importlib as _importlib

__routeros_path__ = 'interface/wifi'
__all__ = ['aaa', 'access_list', 'add', 'cap', 'capsman', 'channel', 'comment', 'configuration', 'dashboard', 'datapath', 'devel', 'disable', 'easymesh', 'edit', 'enable', 'export', 'find', 'flat_snoop', 'frequency_scan', 'get', 'interworking', 'liberate', 'meshpoint_paths', 'monitor', 'move', 'network', 'print', 'provisioning', 'radio', 'registration_table', 'remove', 'reset', 'reset_mac_address', 'roam', 'scan', 'security', 'set', 'sniffer', 'spectral_scan', 'steering', 'trigger_radar', 'wps_client', 'wps_push_button']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'comment', 'devel', 'disable', 'edit', 'enable', 'export', 'find', 'flat_snoop', 'frequency_scan', 'get', 'liberate', 'meshpoint_paths', 'monitor', 'move', 'print', 'remove', 'reset', 'reset_mac_address', 'roam', 'scan', 'set', 'sniffer', 'spectral_scan', 'trigger_radar', 'wps_client', 'wps_push_button'])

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
