"""RouterOS CLI menu ``/routing/pimsm``.

PIM-SM multicast routing: instances, PIM and IGMP/MLD interfaces, rendezvous points (static or bootstrap router), neighbors and the multicast group state. See the PIM-SM page.
"""
import importlib as _importlib

__routeros_path__ = 'routing/pimsm'
__all__ = ['add', 'bsr', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'igmp_interface_template', 'instance', 'interface', 'interface_template', 'move', 'neighbor', 'print', 'remove', 'reset', 'set', 'static_rp', 'uib_g', 'uib_sg']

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
