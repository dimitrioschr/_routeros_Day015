"""RouterOS CLI command ``/system/package/update/check-for-updates``.

Check the MikroTik download server for a newer RouterOS version in the selected release channel.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/package/update/check-for-updates'
__all__ = ['check_for_updates']


@_command(__routeros_path__)
def check_for_updates(*args: _Any, fetch_changelog: _Any = None, changelog: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/package/update/check-for-updates``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, fetch_changelog=fetch_changelog, changelog=changelog, **kwargs)
