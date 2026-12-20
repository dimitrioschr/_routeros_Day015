"""RouterOS CLI command ``/cmr/device/run-script``.

Runs a single-line RouterOS script on each selected device and shows the status and the output of each device. Select the devices with numbers or labels. Without a selection the command fails with "numbers and/or...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/device/run-script'
__all__ = ['run_script']


def run_script(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/device/run-script``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
