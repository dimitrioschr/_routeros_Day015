"""RouterOS CLI command ``/certificate/add-scep``.

RouterOS command reference for /certificate/add-scep.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/add-scep'
__all__ = ['add_scep']


@_command(__routeros_path__)
def add_scep(*args: _Any, name: _Any = None, ca_identity: _Any = None, template: _Any = None, scep_url: _Any = None, challenge_password: _Any = None, on_smart_card: _Any = None, refresh: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/add-scep``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, ca_identity=ca_identity, template=template, scep_url=scep_url, challenge_password=challenge_password, on_smart_card=on_smart_card, refresh=refresh, **kwargs)
