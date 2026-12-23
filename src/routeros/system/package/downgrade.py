"""RouterOS CLI command ``/system/package/downgrade``.

Prompt for a reboot. During the reboot process, the router will try to downgrade RouterOS to the oldest version possible by checking the packages that are uploaded to the router.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/package/downgrade'
__all__ = ['downgrade']


@_command(__routeros_path__)
def downgrade(*args: _Any, name: _Any = None, version: _Any = None, build_time: _Any = None, scheduled: _Any = None, bundle: _Any = None, size: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/package/downgrade``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, version=version, build_time=build_time, scheduled=scheduled, bundle=bundle, size=size, **kwargs)
