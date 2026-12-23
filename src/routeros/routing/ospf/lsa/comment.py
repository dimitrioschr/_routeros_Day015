"""RouterOS CLI command ``/routing/ospf/lsa/comment``.

Built-in ``comment`` verb for menu ``/routing/ospf/lsa``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/ospf/lsa/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, instance: _Any = None, area: _Any = None, link: _Any = None, link_instance_id: _Any = None, type: _Any = None, originator: _Any = None, id: _Any = None, sequence: _Any = None, age: _Any = None, checksum: _Any = None, body: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/ospf/lsa/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, area=area, link=link, link_instance_id=link_instance_id, type=type, originator=originator, id=id, sequence=sequence, age=age, checksum=checksum, body=body, **kwargs)
