"""RouterOS CLI command ``/interface/l2tp-ether/monitor``.

RouterOS command reference for /interface/l2tp-ether/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/l2tp-ether/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, status: _Any = None, circuit_id: _Any = None, cookie_length: _Any = None, header_format: _Any = None, l2_sublayer: _Any = None, remote_sess_id: _Any = None, local_sess_id: _Any = None, control_conn_id: _Any = None, peer_address: _Any = None, encoding: _Any = None, uptime: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/l2tp-ether/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, status=status, circuit_id=circuit_id, cookie_length=cookie_length, header_format=header_format, l2_sublayer=l2_sublayer, remote_sess_id=remote_sess_id, local_sess_id=local_sess_id, control_conn_id=control_conn_id, peer_address=peer_address, encoding=encoding, uptime=uptime, **kwargs)
