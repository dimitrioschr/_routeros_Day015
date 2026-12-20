"""RouterOS CLI command ``/cmr/device/upgrade``.

Starts an upgrade (job) for the selected devices. The upgrade runs as a job in /cmr/upgrade/job, with the same job states and result counters. On the console, the command shows the job's devices and their states...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/device/upgrade'
__all__ = ['upgrade']


def upgrade(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/device/upgrade``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
