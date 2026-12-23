"""RouterOS CLI command ``/certificate/settings/disable``.

Built-in ``disable`` verb for menu ``/certificate/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/settings/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, builtin_trust_store: _Any = None, current_defaults: _Any = None, crl_download: _Any = None, crl_use: _Any = None, crl_store: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/settings/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, builtin_trust_store=builtin_trust_store, current_defaults=current_defaults, crl_download=crl_download, crl_use=crl_use, crl_store=crl_store, **kwargs)
