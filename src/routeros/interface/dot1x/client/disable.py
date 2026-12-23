"""RouterOS CLI command ``/interface/dot1x/client/disable``.

Built-in ``disable`` verb for menu ``/interface/dot1x/client``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/dot1x/client/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, interface: _Any = None, eap_methods: _Any = None, identity: _Any = None, password: _Any = None, anon_identity: _Any = None, certificate: _Any = None, check_certificate: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/dot1x/client/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, eap_methods=eap_methods, identity=identity, password=password, anon_identity=anon_identity, certificate=certificate, check_certificate=check_certificate, status=status, **kwargs)
