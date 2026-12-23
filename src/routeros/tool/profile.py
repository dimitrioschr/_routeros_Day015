"""RouterOS CLI command ``/tool/profile``.

Show CPU usage per RouterOS process type, summed for all cores or per core. See the Profiler guide.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/profile'
__all__ = ['profile']


@_command(__routeros_path__)
def profile(*args: _Any, cpu: _Any = None, name: _Any = None, usage: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/profile``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, cpu=cpu, name=name, usage=usage, **kwargs)
