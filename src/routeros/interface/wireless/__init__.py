"""RouterOS CLI menu ``/interface/wireless``.

Wireless interfaces of the wireless package: the physical radios and the virtual interfaces added with master-interface. See Wireless interface for how the modes, lists and security profiles work together.
"""
import importlib as _importlib

__routeros_path__ = 'interface/wireless'
__all__ = ['access_list', 'add', 'align', 'cap', 'channels', 'comment', 'connect_list', 'disable', 'edit', 'enable', 'export', 'find', 'frequency_monitor', 'get', 'info', 'interworking_profiles', 'manual_tx_power_table', 'monitor', 'move', 'nstreme', 'nstreme_dual', 'print', 'registration_table', 'remove', 'reset', 'reset_configuration', 'reset_mac_address', 'scan', 'security_profiles', 'set', 'setup_repeater', 'sniffer', 'snooper', 'spectral_scan', 'wds', 'wps_client', 'wps_push_button']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'frequency_monitor', 'get', 'monitor', 'move', 'print', 'remove', 'reset', 'reset_configuration', 'reset_mac_address', 'scan', 'set', 'setup_repeater', 'spectral_scan', 'wps_client', 'wps_push_button'])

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
