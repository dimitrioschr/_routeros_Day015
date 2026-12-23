"""RouterOS CLI command ``/interface/ovpn-server/server/export-client-configuration``.

RouterOS command reference for /interface/ovpn-server/server/export-client-configuration.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ovpn-server/server/export-client-configuration'
__all__ = ['export_client_configuration']


@_command(__routeros_path__)
def export_client_configuration(*args: _Any, server: _Any = None, server_address: _Any = None, ca_certificate: _Any = None, client_certificate: _Any = None, client_cert_key: _Any = None, progress: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ovpn-server/server/export-client-configuration``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, server=server, server_address=server_address, ca_certificate=ca_certificate, client_certificate=client_certificate, client_cert_key=client_cert_key, progress=progress, **kwargs)
