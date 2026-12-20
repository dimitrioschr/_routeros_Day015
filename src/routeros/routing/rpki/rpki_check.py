"""RouterOS CLI command ``/routing/rpki/rpki-check``.

Checks a prefix and an origin AS against the ROA data of an RPKI group (prefix origin validation) and prints the state. See RPKI.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/rpki/rpki-check'
__all__ = ['rpki_check']


def rpki_check(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/rpki/rpki-check``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
