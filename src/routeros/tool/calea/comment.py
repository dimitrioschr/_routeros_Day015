"""RouterOS CLI command ``/tool/calea/comment``.

Built-in ``comment`` verb for menu ``/tool/calea``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/calea/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, case_id: _Any = None, case_name: _Any = None, intercept_ip: _Any = None, intercept_port: _Any = None, action: _Any = None, file_root: _Any = None, pcap_file_stop_interval: _Any = None, pcap_file_stop_size: _Any = None, pcap_file_stop_count: _Any = None, pcap_file_hash_method: _Any = None, limited_file_stop_interval: _Any = None, limited_file_hash_method: _Any = None, access_session_id: _Any = None, packets: _Any = None, bytes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/calea/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, case_id=case_id, case_name=case_name, intercept_ip=intercept_ip, intercept_port=intercept_port, action=action, file_root=file_root, pcap_file_stop_interval=pcap_file_stop_interval, pcap_file_stop_size=pcap_file_stop_size, pcap_file_stop_count=pcap_file_stop_count, pcap_file_hash_method=pcap_file_hash_method, limited_file_stop_interval=limited_file_stop_interval, limited_file_hash_method=limited_file_hash_method, access_session_id=access_session_id, packets=packets, bytes=bytes, **kwargs)
