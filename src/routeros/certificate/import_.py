"""RouterOS CLI command ``/certificate/import``.

RouterOS command reference for /certificate/import.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/import'
__all__ = ['import_']


@_command(__routeros_path__)
def import_(*args: _Any, name: _Any = None, file_name: _Any = None, pem: _Any = None, passphrase: _Any = None, trusted: _Any = None, trust_store: _Any = None, no_key_export: _Any = None, certificates_imported: _Any = None, private_keys_imported: _Any = None, files_imported: _Any = None, decryption_failures: _Any = None, keys_with_no_certificate: _Any = None, keys_decrypted: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/import``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, file_name=file_name, pem=pem, passphrase=passphrase, trusted=trusted, trust_store=trust_store, no_key_export=no_key_export, certificates_imported=certificates_imported, private_keys_imported=private_keys_imported, files_imported=files_imported, decryption_failures=decryption_failures, keys_with_no_certificate=keys_with_no_certificate, keys_decrypted=keys_decrypted, **kwargs)
