"""RouterOS CLI command ``/caps-man/rates/disable``.

Built-in ``disable`` verb for menu ``/caps-man/rates``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/rates/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, basic: _Any = None, supported: _Any = None, ht_basic_mcs: _Any = None, ht_supported_mcs: _Any = None, vht_basic_mcs: _Any = None, vht_supported_mcs: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/rates/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, basic=basic, supported=supported, ht_basic_mcs=ht_basic_mcs, ht_supported_mcs=ht_supported_mcs, vht_basic_mcs=vht_basic_mcs, vht_supported_mcs=vht_supported_mcs, **kwargs)
