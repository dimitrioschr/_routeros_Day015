"""RouterOS CLI command ``/cmr/push-button``.

Using this command device pairing can be performed using physical routerboard/reset button on the server device.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/push-button'
__all__ = ['push_button']


@_command(__routeros_path__)
def push_button(*args: _Any, interface: _Any = None, state: _Any = None, error: _Any = None, peer: _Any = None, peer_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/push-button``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, state=state, error=error, peer=peer, peer_id=peer_id, **kwargs)
