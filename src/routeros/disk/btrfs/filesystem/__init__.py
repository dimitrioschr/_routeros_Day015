"""RouterOS CLI menu ``/disk/btrfs/filesystem``.

RouterOS directory reference for /disk/btrfs/filesystem.
"""
import importlib as _importlib

__routeros_path__ = 'disk/btrfs/filesystem'
__all__ = ['add', 'add_device', 'balance_cancel', 'balance_start', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'move', 'print', 'remove', 'remove_device', 'replace_cancel', 'replace_device', 'reset', 'reset_counters', 'scrub_cancel', 'scrub_start', 'set']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'add_device', 'balance_cancel', 'balance_start', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'move', 'print', 'remove', 'remove_device', 'replace_cancel', 'replace_device', 'reset', 'reset_counters', 'scrub_cancel', 'scrub_start', 'set'])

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
