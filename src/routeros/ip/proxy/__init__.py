"""RouterOS CLI menu ``/ip/proxy``.

Settings of the web proxy. The proxy forwards the requests of its clients, HTTP, HTTPS (CONNECT) and FTP, and of connections redirected to it with destination NAT, and it caches HTTP responses. Changing any setting...
"""
import importlib as _importlib

__routeros_path__ = 'ip/proxy'
__all__ = ['access', 'add', 'cache', 'cache_contents', 'clear_cache', 'comment', 'connections', 'direct', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'inserts', 'lookups', 'monitor', 'move', 'print', 'refreshes', 'remove', 'reset', 'reset_html', 'set']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'clear_cache', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'monitor', 'move', 'print', 'remove', 'reset', 'reset_html', 'set'])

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
