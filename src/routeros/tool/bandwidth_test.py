"""RouterOS CLI command ``/tool/bandwidth-test``.

Runs a bandwidth test against the bandwidth test server of another RouterOS device (/tool/bandwidth-server) and prints the results every second until duration ends or you stop it. The test sends TCP or UDP traffic in...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/bandwidth-test'
__all__ = ['bandwidth_test']


def bandwidth_test(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/bandwidth-test``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
