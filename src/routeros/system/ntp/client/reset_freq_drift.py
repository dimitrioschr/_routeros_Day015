"""RouterOS CLI command ``/system/ntp/client/reset-freq-drift``.

Resets the client's measured frequency drift of the local clock to zero, discarding the correction the client has learned. The estimate is rebuilt as the client keeps polling its servers. See the NTP guide.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/ntp/client/reset-freq-drift'
__all__ = ['reset_freq_drift']


def reset_freq_drift(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/ntp/client/reset-freq-drift``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
