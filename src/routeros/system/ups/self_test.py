"""RouterOS CLI command ``/system/ups/self-test``.

RouterOS command reference for /system/ups/self-test.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ups/self-test'
__all__ = ['self_test']


@_command(__routeros_path__)
def self_test(*args: _Any, hid_test_type: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ups/self-test``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, hid_test_type=hid_test_type, **kwargs)
