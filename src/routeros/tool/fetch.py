"""RouterOS CLI command ``/tool/fetch``.

Download and upload files and make HTTP requests from the console or scripts. See the Fetch guide.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/fetch'
__all__ = ['fetch']


def fetch(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/fetch``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
