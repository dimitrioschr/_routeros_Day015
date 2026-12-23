"""RouterOS CLI command ``/tool/traffic-monitor/export``.

Built-in ``export`` verb for menu ``/tool/traffic-monitor``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/traffic-monitor/export'
__all__ = ['export']


@_command(__routeros_path__)
def export(*args: _Any, name: _Any = None, interface: _Any = None, traffic: _Any = None, trigger: _Any = None, threshold: _Any = None, on_event: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/traffic-monitor/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, interface=interface, traffic=traffic, trigger=trigger, threshold=threshold, on_event=on_event, **kwargs)
