"""RouterOS CLI command ``/certificate/scep-server/otp/add``.

Built-in ``add`` verb for menu ``/certificate/scep-server/otp``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/scep-server/otp/add'
__all__ = ['add']


def add(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/scep-server/otp/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
