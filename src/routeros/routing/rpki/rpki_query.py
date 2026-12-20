"""RouterOS CLI command ``/routing/rpki/rpki-query``.

Lists the ROAs of an RPKI group that cover a prefix: the ROA prefix, its maximum length and its origin AS. See RPKI.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/rpki/rpki-query'
__all__ = ['rpki_query']


def rpki_query(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/rpki/rpki-query``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
