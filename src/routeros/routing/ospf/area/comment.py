"""RouterOS CLI command ``/routing/ospf/area/comment``.

Built-in ``comment`` verb for menu ``/routing/ospf/area``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/ospf/area/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, instance: _Any = None, area_id: _Any = None, type: _Any = None, no_summaries: _Any = None, default_cost: _Any = None, nssa_translator: _Any = None, transit_capable: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/ospf/area/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, instance=instance, area_id=area_id, type=type, no_summaries=no_summaries, default_cost=default_cost, nssa_translator=nssa_translator, transit_capable=transit_capable, **kwargs)
