"""Python access to the MikroTik RouterOS 7 CLI command tree.

Each menu becomes a subpackage and each runnable command a module
exposing a function of the same name. Submenus and commands are
loaded lazily on attribute access::

    import routeros
    routeros.ip.address.add(address='192.168.88.2/24', interface='ether1')

Register a transport with :func:`set_executor` to execute commands.
"""
import importlib as _importlib

from ._runtime import (
    Command,
    bind,
    clear_executor,
    command,
    get_executor,
    invoke,
    resolve,
    set_executor,
)

__all__ = ['Command', 'add', 'app', 'beep', 'bind', 'blink', 'caps_man', 'certificate', 'clear_executor', 'cmr', 'command', 'comment', 'console', 'container', 'disable', 'disk', 'dude', 'edit', 'enable', 'environment', 'export', 'file', 'find', 'get', 'get_executor', 'import_', 'interface', 'invoke', 'iot', 'ip', 'ipv6', 'lcd', 'log', 'move', 'mpls', 'openflow', 'partitions', 'password', 'port', 'ppp', 'print', 'queue', 'quit', 'radius', 'redo', 'remove', 'reset', 'resolve', 'root', 'routing', 'safe_mode', 'set', 'set_executor', 'snmp', 'special_login', 'system', 'task', 'tool', 'tr069_client', 'undo', 'user', 'user_manager', 'zerotier']
__routeros_path__ = ''

_GENERATED = frozenset(['add', 'app', 'beep', 'blink', 'caps_man', 'certificate', 'cmr', 'comment', 'console', 'container', 'disable', 'disk', 'dude', 'edit', 'enable', 'environment', 'export', 'file', 'find', 'get', 'import_', 'interface', 'iot', 'ip', 'ipv6', 'lcd', 'log', 'move', 'mpls', 'openflow', 'partitions', 'password', 'port', 'ppp', 'print', 'queue', 'quit', 'radius', 'redo', 'remove', 'reset', 'root', 'routing', 'safe_mode', 'set', 'snmp', 'special_login', 'system', 'task', 'tool', 'tr069_client', 'undo', 'user', 'user_manager', 'zerotier'])
_COMMANDS = frozenset(['add', 'beep', 'blink', 'comment', 'disable', 'edit', 'enable', 'export', 'find', 'get', 'import_', 'move', 'password', 'print', 'quit', 'redo', 'remove', 'reset', 'set', 'undo'])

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
    if name in _GENERATED:
        module = _importlib.import_module(f"{__name__}.{name}")
        value = getattr(module, name, module)
        globals()[name] = value
        return value
    raise AttributeError(f'module {__name__!r} has no attribute {name!r}')


def __dir__():
    public = {k for k in globals() if not k.startswith('_')}
    return sorted(public | _GENERATED)
