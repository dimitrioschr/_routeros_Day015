"""RouterOS CLI command ``/cmr/upgrade/version-check``.

Lists the newest version available for each upgrade channel that is configured in an upgrade rule. Channels that no rule uses are not checked.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/upgrade/version-check'
__all__ = ['version_check']


def version_check(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/upgrade/version-check``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
