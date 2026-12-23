"""RouterOS CLI command ``/ip/ssh/regenerate-host-key``.

Generates new and replaces the current set of private keys (RSA, Ed25519 or ECDSA) on the router. Previously imported keys may stop working.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ssh/regenerate-host-key'
__all__ = ['regenerate_host_key']


@_command(__routeros_path__)
def regenerate_host_key(*args: _Any, ciphers: _Any = None, forwarding_enabled: _Any = None, password_authentication: _Any = None, publickey_authentication_options: _Any = None, strong_crypto: _Any = None, known_hosts_validation: _Any = None, known_hosts_trusted_subnets: _Any = None, host_key_size: _Any = None, host_key_type: _Any = None, host_key_fingerprint: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ssh/regenerate-host-key``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ciphers=ciphers, forwarding_enabled=forwarding_enabled, password_authentication=password_authentication, publickey_authentication_options=publickey_authentication_options, strong_crypto=strong_crypto, known_hosts_validation=known_hosts_validation, known_hosts_trusted_subnets=known_hosts_trusted_subnets, host_key_size=host_key_size, host_key_type=host_key_type, host_key_fingerprint=host_key_fingerprint, **kwargs)
