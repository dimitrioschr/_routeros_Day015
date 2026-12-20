"""RouterOS CLI menu ``/routing/bgp/session``.

BGP sessions: read-only state of each session, already established, not yet connected or disconnected. RouterOS creates an entry when the peer answers and names it after the connection, -. When a session goes down,...
"""
import importlib as _importlib

__routeros_path__ = 'routing/bgp/session'
__all__ = ['add', 'clear', 'comment', 'disable', 'dump_saved_advertisements', 'edit', 'enable', 'export', 'find', 'get', 'move', 'print', 'refresh', 'remove', 'resend', 'reset', 'set', 'stop']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'clear', 'comment', 'disable', 'dump_saved_advertisements', 'edit', 'enable', 'export', 'find', 'get', 'move', 'print', 'refresh', 'remove', 'resend', 'reset', 'set', 'stop'])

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
