"""RouterOS CLI command ``/interface/wireless/frequency-monitor``.

RouterOS command reference for /interface/wireless/frequency-monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/frequency-monitor'
__all__ = ['frequency_monitor']


@_command(__routeros_path__)
def frequency_monitor(*args: _Any, freq: _Any = None, use: _Any = None, nf: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/frequency-monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, freq=freq, use=use, nf=nf, **kwargs)
