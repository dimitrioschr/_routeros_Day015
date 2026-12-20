"""RouterOS CLI command ``/iot/bluetooth/decode-ad``.

RouterOS command reference for /iot/bluetooth/decode-ad.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/bluetooth/decode-ad'
__all__ = ['decode_ad']


def decode_ad(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/bluetooth/decode-ad``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
