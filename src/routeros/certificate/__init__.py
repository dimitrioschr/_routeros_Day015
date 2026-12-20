"""RouterOS CLI menu ``/certificate``.

RouterOS directory reference for /certificate.
"""
import importlib as _importlib

__routeros_path__ = 'certificate'
__all__ = ['acme_renew', 'add', 'add_acme', 'add_scep', 'builtin', 'card_reinstall', 'card_verify', 'comment', 'create_certificate_request', 'crl', 'disable', 'edit', 'enable', 'enable_ssl_certificate', 'export', 'export_certificate', 'find', 'get', 'import_', 'issued_revoke', 'move', 'print', 'remove', 'reset', 'scep_renew', 'scep_server', 'set', 'settings', 'sign', 'sign_certificate_request']

_CHILDREN = frozenset(__all__)
_COMMANDS = frozenset(['acme_renew', 'add', 'add_acme', 'add_scep', 'card_reinstall', 'card_verify', 'comment', 'create_certificate_request', 'disable', 'edit', 'enable', 'enable_ssl_certificate', 'export', 'export_certificate', 'find', 'get', 'import_', 'issued_revoke', 'move', 'print', 'remove', 'reset', 'scep_renew', 'set', 'sign', 'sign_certificate_request'])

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
