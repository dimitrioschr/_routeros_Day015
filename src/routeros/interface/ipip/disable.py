"""RouterOS CLI command ``/interface/ipip/disable``.

Built-in ``disable`` verb for menu ``/interface/ipip``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ipip/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, mtu: _Any = None, local_address: _Any = None, remote_address: _Any = None, keepalive: _Any = None, dscp: _Any = None, clamp_tcp_mss: _Any = None, dont_fragment: _Any = None, ipsec_secret: _Any = None, allow_fast_path: _Any = None, actual_mtu: _Any = None, current_remote_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ipip/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, local_address=local_address, remote_address=remote_address, keepalive=keepalive, dscp=dscp, clamp_tcp_mss=clamp_tcp_mss, dont_fragment=dont_fragment, ipsec_secret=ipsec_secret, allow_fast_path=allow_fast_path, actual_mtu=actual_mtu, current_remote_address=current_remote_address, **kwargs)
