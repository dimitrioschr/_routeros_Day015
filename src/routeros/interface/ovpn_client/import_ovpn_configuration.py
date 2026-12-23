"""RouterOS CLI command ``/interface/ovpn-client/import-ovpn-configuration``.

RouterOS command reference for /interface/ovpn-client/import-ovpn-configuration.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ovpn-client/import-ovpn-configuration'
__all__ = ['import_ovpn_configuration']


@_command(__routeros_path__)
def import_ovpn_configuration(*args: _Any, file_name: _Any = None, skip_cert_import: _Any = None, key_passphrase: _Any = None, ovpn_user: _Any = None, ovpn_password: _Any = None, progress: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ovpn-client/import-ovpn-configuration``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file_name=file_name, skip_cert_import=skip_cert_import, key_passphrase=key_passphrase, ovpn_user=ovpn_user, ovpn_password=ovpn_password, progress=progress, **kwargs)
