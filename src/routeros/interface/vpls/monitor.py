"""RouterOS CLI command ``/interface/vpls/monitor``.

Command displays the current VPLS interface status.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/vpls/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, remote_label: _Any = None, local_label: _Any = None, remote_status: _Any = None, remote_group: _Any = None, te_tunnel: _Any = None, nexthops: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/vpls/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, remote_label=remote_label, local_label=local_label, remote_status=remote_status, remote_group=remote_group, te_tunnel=te_tunnel, nexthops=nexthops, **kwargs)
