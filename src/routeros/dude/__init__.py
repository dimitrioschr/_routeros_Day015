"""RouterOS CLI menu ``/dude``.

RouterOS settings reference for /dude.
"""
import importlib as _importlib

__routeros_path__ = 'dude'
__all__ = ['add', 'agent', 'comment', 'device', 'device_type', 'disable', 'edit', 'enable', 'export', 'export_db', 'find', 'get', 'import_db', 'move', 'notification', 'print', 'probe', 'remove', 'reset', 'ros', 'service', 'set', 'settings', 'vacuum_db']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'comment', 'disable', 'edit', 'enable', 'export', 'export_db', 'find', 'get', 'import_db', 'move', 'print', 'remove', 'reset', 'set', 'vacuum_db'])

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
