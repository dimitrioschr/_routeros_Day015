"""RouterOS CLI command ``/interface/wireless/align/test-audio``.

RouterOS command reference for /interface/wireless/align/test-audio.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/align/test-audio'
__all__ = ['test_audio']


@_command(__routeros_path__)
def test_audio(*args: _Any, test_value: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/align/test-audio``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, test_value=test_value, **kwargs)
