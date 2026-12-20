"""RouterOS CLI command ``/import``.

Runs a script file (.rsc) line by line, for example a configuration made with export. The import adds to the existing configuration and stops at the first line that fails; the lines before it stay applied. See...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'import'
__all__ = ['import_']


def import_(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/import``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
