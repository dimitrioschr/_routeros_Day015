"""RouterOS CLI command ``/interface/wireless/spectral-scan``.

RouterOS command reference for /interface/wireless/spectral-scan.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/spectral-scan'
__all__ = ['spectral_scan']


@_command(__routeros_path__)
def spectral_scan(*args: _Any, range: _Any = None, show_interference: _Any = None, samples: _Any = None, buckets: _Any = None, peak_hold_time: _Any = None, save_file_name: _Any = None, freq: _Any = None, interference: _Any = None, dbm: _Any = None, graph: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/spectral-scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, range=range, show_interference=show_interference, samples=samples, buckets=buckets, peak_hold_time=peak_hold_time, save_file_name=save_file_name, freq=freq, interference=interference, dbm=dbm, graph=graph, **kwargs)
