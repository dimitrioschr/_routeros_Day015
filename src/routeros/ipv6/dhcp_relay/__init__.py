"""RouterOS CLI menu ``/ipv6/dhcp-relay``.

The DHCPv6 relay forwards DHCPv6 messages from clients on its interface to DHCPv6 servers, wrapped in Relay-Forward messages, and delivers the servers' Relay-Reply messages back to the clients. For an overview, see...
"""
import importlib as _importlib

__routeros_path__ = 'ipv6/dhcp-relay'
__all__ = ['add', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'monitor', 'move', 'option', 'print', 'remove', 'reset', 'reset_counters', 'routes', 'set']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'monitor', 'move', 'print', 'remove', 'reset', 'reset_counters', 'set'])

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
