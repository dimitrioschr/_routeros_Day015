"""RouterOS CLI menu ``/cmr``.

Settings of the CMR server, the router that controls a fleet of CMR clients. Enable the server with enabled=yes; it then distributes software packages, discovers and tracks the devices, and evaluates the alert rules...
"""
import importlib as _importlib

__routeros_path__ = 'cmr'
__all__ = ['add', 'alert', 'client', 'comment', 'device', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'layout', 'move', 'print', 'push_button', 'remove', 'reset', 'set', 'upgrade', 'vlan', 'wifi']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'move', 'print', 'push_button', 'remove', 'reset', 'set'])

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
