"""RouterOS CLI command ``/certificate/export-certificate``.

RouterOS command reference for /certificate/export-certificate.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/export-certificate'
__all__ = ['export_certificate']


@_command(__routeros_path__)
def export_certificate(*args: _Any, export_passphrase: _Any = None, type: _Any = None, file_name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/export-certificate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, export_passphrase=export_passphrase, type=type, file_name=file_name, **kwargs)
