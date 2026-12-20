"""RouterOS CLI command ``/cmr/upgrade/job/show-devices``.

Shows the devices the selected job covers. A scheduled job resolves its device list only when the job starts, so the output for a job that has not started yet can be empty.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/upgrade/job/show-devices'
__all__ = ['show_devices']


def show_devices(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/upgrade/job/show-devices``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
