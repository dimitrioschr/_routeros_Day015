"""RouterOS CLI menu ``/disk``.

RouterOS directory reference for /disk.
"""
import importlib as _importlib

__routeros_path__ = 'disk'
__all__ = ['add', 'blink', 'btrfs', 'check', 'comment', 'copy', 'disable', 'edit', 'eject', 'enable', 'export', 'find', 'format', 'get', 'monitor_traffic', 'move', 'nvme_discover', 'print', 'raid_scrub', 'raid_scrub_cancel', 'remove', 'repair', 'reset', 'reset_counters', 'scan', 'set', 'settings', 'smart_info', 'test', 'trim']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['add', 'blink', 'check', 'comment', 'copy', 'disable', 'edit', 'eject', 'enable', 'export', 'find', 'format', 'get', 'monitor_traffic', 'move', 'nvme_discover', 'print', 'raid_scrub', 'raid_scrub_cancel', 'remove', 'repair', 'reset', 'reset_counters', 'scan', 'set', 'smart_info', 'test', 'trim'])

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
