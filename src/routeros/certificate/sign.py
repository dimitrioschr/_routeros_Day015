"""RouterOS CLI command ``/certificate/sign``.

RouterOS command reference for /certificate/sign.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/sign'
__all__ = ['sign']


@_command(__routeros_path__)
def sign(*args: _Any, name: _Any = None, ca_crl_host: _Any = None, ca_on_smart_card: _Any = None, ca: _Any = None, progress: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/sign``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, ca_crl_host=ca_crl_host, ca_on_smart_card=ca_on_smart_card, ca=ca, progress=progress, **kwargs)
