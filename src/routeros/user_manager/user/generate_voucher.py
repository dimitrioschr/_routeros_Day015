"""RouterOS CLI command ``/user-manager/user/generate-voucher``.

Writes the names and passwords of the given users to a file in um5files/PRIVATE/GENERATED/vouchers, from a template.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/user/generate-voucher'
__all__ = ['generate_voucher']


def generate_voucher(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/user/generate-voucher``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
