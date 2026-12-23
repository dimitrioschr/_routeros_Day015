"""RouterOS CLI command ``/system/ntp/client/reset-freq-drift``.

Resets the client's measured frequency drift of the local clock to zero, discarding the correction the client has learned. The estimate is rebuilt as the client keeps polling its servers. See the NTP guide.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ntp/client/reset-freq-drift'
__all__ = ['reset_freq_drift']


@_command(__routeros_path__)
def reset_freq_drift(*args: _Any, enabled: _Any = None, mode: _Any = None, servers: _Any = None, vrf: _Any = None, freq_drift: _Any = None, status: _Any = None, synced_server: _Any = None, synced_stratum: _Any = None, system_offset: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ntp/client/reset-freq-drift``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, mode=mode, servers=servers, vrf=vrf, freq_drift=freq_drift, status=status, synced_server=synced_server, synced_stratum=synced_stratum, system_offset=system_offset, **kwargs)
