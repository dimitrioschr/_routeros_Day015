"""RouterOS CLI command ``/cmr/upgrade/job/run-next``.

Runs the next scheduled upgrade job right away. For a job of an upgrade rule, the job starts as a new run, and the originally scheduled job remains scheduled. A job scheduled with /cmr/device/upgrade has no schedule...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/upgrade/job/run-next'
__all__ = ['run_next']


def run_next(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/upgrade/job/run-next``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
