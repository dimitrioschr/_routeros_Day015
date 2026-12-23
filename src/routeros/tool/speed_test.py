"""RouterOS CLI command ``/tool/speed-test``.

Measures the link to another MikroTik router in one run: ping round-trip time, jitter and loss, then TCP and UDP throughput in both directions, through the bandwidth test server of the remote router...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/speed-test'
__all__ = ['speed_test']


@_command(__routeros_path__)
def speed_test(*args: _Any, address: _Any = None, connection_count: _Any = None, test_duration: _Any = None, user: _Any = None, password: _Any = None, status: _Any = None, time_remaining: _Any = None, ping_min_avg_max: _Any = None, jitter_min_avg_max: _Any = None, loss: _Any = None, tcp_download: _Any = None, tcp_upload: _Any = None, udp_download: _Any = None, udp_upload: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/speed-test``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, connection_count=connection_count, test_duration=test_duration, user=user, password=password, status=status, time_remaining=time_remaining, ping_min_avg_max=ping_min_avg_max, jitter_min_avg_max=jitter_min_avg_max, loss=loss, tcp_download=tcp_download, tcp_upload=tcp_upload, udp_download=udp_download, udp_upload=udp_upload, **kwargs)
