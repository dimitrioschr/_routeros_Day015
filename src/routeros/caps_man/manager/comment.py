"""RouterOS CLI command ``/caps-man/manager/comment``.

Built-in ``comment`` verb for menu ``/caps-man/manager``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/manager/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, enabled: _Any = None, certificate: _Any = None, ca_certificate: _Any = None, package_path: _Any = None, upgrade_policy: _Any = None, require_peer_certificate: _Any = None, generated_certificate: _Any = None, generated_ca_certificate: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/manager/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, certificate=certificate, ca_certificate=ca_certificate, package_path=package_path, upgrade_policy=upgrade_policy, require_peer_certificate=require_peer_certificate, generated_certificate=generated_certificate, generated_ca_certificate=generated_ca_certificate, **kwargs)
