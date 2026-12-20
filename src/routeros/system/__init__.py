"""RouterOS CLI menu ``/system``.
"""
import importlib as _importlib

__routeros_path__ = 'system'
__all__ = ['backup', 'check_disk', 'check_installation', 'clock', 'console', 'dashboard', 'default_configuration', 'device_mode', 'gps', 'health', 'history', 'identity', 'keymat_provider', 'leds', 'license', 'logging', 'note', 'ntp', 'package', 'ptp', 'reboot', 'regulatory', 'reset_configuration', 'resource', 'routerboard', 'rtrace', 'scheduler', 'script', 'serial_terminal', 'shutdown', 'ssh', 'ssh_exec', 'sup_output', 'swos', 'telnet', 'ups', 'watchdog']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['check_disk', 'check_installation', 'reboot', 'reset_configuration', 'serial_terminal', 'shutdown', 'ssh', 'ssh_exec', 'sup_output', 'telnet'])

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
