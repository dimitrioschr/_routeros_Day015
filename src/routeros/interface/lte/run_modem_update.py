"""RouterOS CLI command ``/interface/lte/run-modem-update``.

RouterOS command reference for /interface/lte/run-modem-update.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/lte/run-modem-update'
__all__ = ['run_modem_update']


def run_modem_update(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/lte/run-modem-update``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
