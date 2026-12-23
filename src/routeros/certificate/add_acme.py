"""RouterOS CLI command ``/certificate/add-acme``.

RouterOS command reference for /certificate/add-acme.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/add-acme'
__all__ = ['add_acme']


@_command(__routeros_path__)
def add_acme(*args: _Any, name: _Any = None, domain_names: _Any = None, directory_url: _Any = None, eab_kid: _Any = None, eab_key_b64: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/add-acme``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, domain_names=domain_names, directory_url=directory_url, eab_kid=eab_kid, eab_key_b64=eab_key_b64, **kwargs)
