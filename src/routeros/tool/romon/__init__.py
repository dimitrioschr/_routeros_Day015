"""RouterOS CLI menu ``/tool/romon``.

Settings of the RoMON (Router Management Overlay Network) service. See the RoMON guide.
"""
import importlib as _importlib

__routeros_path__ = 'tool/romon'
__all__ = ['add', 'comment', 'disable', 'discover', 'edit', 'enable', 'export', 'find', 'get', 'move', 'ping', 'port', 'print', 'remove', 'reset', 'set', 'ssh']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'comment', 'disable', 'discover', 'edit', 'enable', 'export', 'find', 'get', 'move', 'ping', 'print', 'remove', 'reset', 'set', 'ssh'])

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
