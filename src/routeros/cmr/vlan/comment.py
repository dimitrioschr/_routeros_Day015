"""RouterOS CLI command ``/cmr/vlan/comment``.

Built-in ``comment`` verb for menu ``/cmr/vlan``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/vlan/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, labels: _Any = None, port_labels: _Any = None, vlan_ids: _Any = None, role: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/vlan/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, labels=labels, port_labels=port_labels, vlan_ids=vlan_ids, role=role, **kwargs)
