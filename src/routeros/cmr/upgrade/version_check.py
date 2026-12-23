"""RouterOS CLI command ``/cmr/upgrade/version-check``.

Lists the newest version available for each upgrade channel that is configured in an upgrade rule. Channels that no rule uses are not checked.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/upgrade/version-check'
__all__ = ['version_check']


@_command(__routeros_path__)
def version_check(*args: _Any, channel: _Any = None, version: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/upgrade/version-check``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, channel=channel, version=version, **kwargs)
