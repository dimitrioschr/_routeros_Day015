"""RouterOS CLI menu ``/interface/vxlan``.

Create and configure Virtual eXtensible Local Area Network (VXLAN) interfaces for Layer 2 overlays over routed IPv4 or IPv6 underlays. Interfaces can carry a comment. See the VXLAN guide for forwarding, configuration...
"""
import importlib as _importlib

__routeros_path__ = 'interface/vxlan'
__all__ = ['add', 'comment', 'disable', 'edit', 'enable', 'export', 'fdb', 'find', 'get', 'move', 'print', 'remove', 'reset', 'set', 'vteps']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'move', 'print', 'remove', 'reset', 'set'])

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
