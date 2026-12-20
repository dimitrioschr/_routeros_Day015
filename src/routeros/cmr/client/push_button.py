"""RouterOS CLI command ``/cmr/client/push-button``.

Using this command device pairing can be performed using physical routerboard/reset button on the client device.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/client/push-button'
__all__ = ['push_button']


def push_button(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/client/push-button``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
