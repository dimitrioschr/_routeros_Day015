"""RouterOS CLI menu ``/system/package/local-update``.

Instead of connecting directly to MikroTik servers, you can upload package files to one of your local RouterOS devices and use it as a local package server.
"""
import importlib as _importlib

__routeros_path__ = 'system/package/local-update'
__all__ = ['add', 'comment', 'disable', 'download', 'download_all', 'edit', 'enable', 'export', 'find', 'get', 'mirror', 'move', 'print', 'refresh', 'remove', 'reset', 'set', 'update_package_source']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'comment', 'disable', 'download', 'download_all', 'edit', 'enable', 'export', 'find', 'get', 'move', 'print', 'refresh', 'remove', 'reset', 'set'])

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
