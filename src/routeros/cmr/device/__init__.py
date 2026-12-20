"""RouterOS CLI menu ``/cmr/device``.

Devices managed by this CMR server. A device appears in the list as soon as it connects to the server, with the P flag until the pairing is approved. The server itself is shown as the device with the L flag. Use the...
"""
import importlib as _importlib

__routeros_path__ = 'cmr/device'
__all__ = ['add', 'apptraffic', 'comment', 'dashboard', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'move', 'pair', 'print', 'reboot', 'remove', 'reset', 'run_script', 'set', 'upgrade', 'wifi_logs']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'apptraffic', 'comment', 'dashboard', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'move', 'pair', 'print', 'reboot', 'remove', 'reset', 'run_script', 'set', 'upgrade', 'wifi_logs'])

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
