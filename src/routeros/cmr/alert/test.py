"""RouterOS CLI command ``/cmr/alert/test``.

Runs the actions of the alert rule immediately, as if the rule had fired, with [placeholder] values in place of the real device data. Use it to verify that the actions work without waiting for a condition to appear...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/alert/test'
__all__ = ['test']


def test(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/alert/test``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
