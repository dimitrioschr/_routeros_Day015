"""RouterOS CLI command ``/cmr/client/forget``.

Forgets the pairing on the client. The client stays connected to the CMR server and waits for a new pairing; the server keeps its approval of the device. To revoke the device, remove it from /cmr/device on the server.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/client/forget'
__all__ = ['forget']


def forget(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/client/forget``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
