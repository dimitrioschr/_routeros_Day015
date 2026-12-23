"""RouterOS CLI command ``/interface/sstp-server/server/disable``.

Built-in ``disable`` verb for menu ``/interface/sstp-server/server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/sstp-server/server/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, enabled: _Any = None, port: _Any = None, max_mtu: _Any = None, max_mru: _Any = None, mrru: _Any = None, keepalive_timeout: _Any = None, default_profile: _Any = None, authentication: _Any = None, certificate: _Any = None, verify_client_certificate: _Any = None, pfs: _Any = None, tls_version: _Any = None, ciphers: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/sstp-server/server/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, port=port, max_mtu=max_mtu, max_mru=max_mru, mrru=mrru, keepalive_timeout=keepalive_timeout, default_profile=default_profile, authentication=authentication, certificate=certificate, verify_client_certificate=verify_client_certificate, pfs=pfs, tls_version=tls_version, ciphers=ciphers, **kwargs)
