"""RouterOS CLI menu ``/cmr/layout``.

Topology configuration; the topology itself can only be displayed in the GUI, not in the CLI.
"""
import importlib as _importlib

__routeros_path__ = 'cmr/layout'
__all__ = ['add', 'add_devices', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'link', 'move', 'node', 'print', 'rebuild_links', 'remove', 'reset', 'set']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'add_devices', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'move', 'print', 'rebuild_links', 'remove', 'reset', 'set'])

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
