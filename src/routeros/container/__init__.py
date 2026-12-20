"""RouterOS CLI menu ``/container``.

Containers run Linux container images (OCI) on the router. The container package must be installed and the container feature enabled in device-mode. See Container.
"""
import importlib as _importlib

__routeros_path__ = 'container'
__all__ = ['add', 'check_update', 'comment', 'config', 'disable', 'edit', 'enable', 'envs', 'export', 'find', 'get', 'kill', 'layers', 'log', 'mounts', 'move', 'print', 'remove', 'repull', 'reset', 'restart', 'save', 'set', 'start', 'stop', 'update']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'check_update', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'kill', 'move', 'print', 'remove', 'repull', 'reset', 'restart', 'save', 'set', 'start', 'stop', 'update'])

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
