"""RouterOS CLI command ``/tool/apptraffic/stats/comment``.

Built-in ``comment`` verb for menu ``/tool/apptraffic/stats``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/apptraffic/stats/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, application: _Any = None, category: _Any = None, bytes_out: _Any = None, percent_out: _Any = None, bytes_in: _Any = None, percent_in: _Any = None, bytes_out_minute: _Any = None, percent_out_minute: _Any = None, bytes_in_minute: _Any = None, percent_in_minute: _Any = None, bytes_out_ten_minute: _Any = None, percent_out_ten_minute: _Any = None, bytes_in_ten_minute: _Any = None, percent_in_ten_minute: _Any = None, bytes_out_hour: _Any = None, percent_out_hour: _Any = None, bytes_in_hour: _Any = None, percent_in_hour: _Any = None, bytes_out_day: _Any = None, percent_out_day: _Any = None, bytes_in_day: _Any = None, percent_in_day: _Any = None, bytes_out_week: _Any = None, percent_out_week: _Any = None, bytes_in_week: _Any = None, percent_in_week: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/apptraffic/stats/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, application=application, category=category, bytes_out=bytes_out, percent_out=percent_out, bytes_in=bytes_in, percent_in=percent_in, bytes_out_minute=bytes_out_minute, percent_out_minute=percent_out_minute, bytes_in_minute=bytes_in_minute, percent_in_minute=percent_in_minute, bytes_out_ten_minute=bytes_out_ten_minute, percent_out_ten_minute=percent_out_ten_minute, bytes_in_ten_minute=bytes_in_ten_minute, percent_in_ten_minute=percent_in_ten_minute, bytes_out_hour=bytes_out_hour, percent_out_hour=percent_out_hour, bytes_in_hour=bytes_in_hour, percent_in_hour=percent_in_hour, bytes_out_day=bytes_out_day, percent_out_day=percent_out_day, bytes_in_day=bytes_in_day, percent_in_day=percent_in_day, bytes_out_week=bytes_out_week, percent_out_week=percent_out_week, bytes_in_week=bytes_in_week, percent_in_week=percent_in_week, **kwargs)
