"""RouterOS CLI menu ``/interface/bridge``.

Changing certain properties restarts the bridge spanning tree, so non-edge ports can be blocked for a while until the topology is recalculated and packets are dropped in the meantime. Take this into account on...
"""
import importlib as _importlib

__routeros_path__ = 'interface/bridge'
__all__ = ['add', 'calea', 'comment', 'disable', 'edit', 'enable', 'export', 'filter', 'find', 'get', 'host', 'mdb', 'monitor', 'move', 'msti', 'nat', 'port', 'print', 'remove', 'reset', 'set', 'settings', 'vlan']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'monitor', 'move', 'print', 'remove', 'reset', 'set'])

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
