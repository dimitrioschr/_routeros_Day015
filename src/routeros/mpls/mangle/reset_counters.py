"""RouterOS CLI command ``/mpls/mangle/reset-counters``.

RouterOS command reference for /mpls/mangle/reset-counters.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'mpls/mangle/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, chain: _Any = None, exp: _Any = None, set_exp: _Any = None, set_mark: _Any = None, packets: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/mpls/mangle/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, chain=chain, exp=exp, set_exp=set_exp, set_mark=set_mark, packets=packets, **kwargs)
