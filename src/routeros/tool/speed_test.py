"""RouterOS CLI command ``/tool/speed-test``.

Measures the link to another MikroTik router in one run: ping round-trip time, jitter and loss, then TCP and UDP throughput in both directions, through the bandwidth test server of the remote router...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/speed-test'
__all__ = ['speed_test']


def speed_test(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/speed-test``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
