"""RouterOS CLI command ``/user-manager/generate-report``.

Writes the sessions to a file in um5files/PRIVATE/GENERATED/reports, from a template.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/generate-report'
__all__ = ['generate_report']


def generate_report(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/generate-report``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
