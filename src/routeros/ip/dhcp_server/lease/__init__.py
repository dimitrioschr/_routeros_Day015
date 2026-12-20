"""RouterOS CLI menu ``/ip/dhcp-server/lease``.

Leases of the DHCP servers. Dynamic leases are created when clients get an address from a pool; static leases give a specific client a fixed address, a pool, or its own settings. For details, see DHCP Server.
"""
import importlib as _importlib

__routeros_path__ = 'ip/dhcp-server/lease'
__all__ = ['add', 'check_status', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'make_static', 'move', 'print', 'remove', 'reset', 'send_reconfigure', 'set']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'check_status', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'make_static', 'move', 'print', 'remove', 'reset', 'send_reconfigure', 'set'])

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
