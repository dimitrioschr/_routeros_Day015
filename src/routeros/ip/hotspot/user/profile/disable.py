"""RouterOS CLI command ``/ip/hotspot/user/profile/disable``.

Built-in ``disable`` verb for menu ``/ip/hotspot/user/profile``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/user/profile/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, address_pool: _Any = None, session_timeout: _Any = None, idle_timeout: _Any = None, keepalive_timeout: _Any = None, status_autorefresh: _Any = None, shared_users: _Any = None, add_mac_cookie: _Any = None, mac_cookie_timeout: _Any = None, rate_limit: _Any = None, insert_queue_before: _Any = None, parent_queue: _Any = None, queue_type: _Any = None, address_list: _Any = None, incoming_filter: _Any = None, outgoing_filter: _Any = None, incoming_packet_mark: _Any = None, outgoing_packet_mark: _Any = None, on_login: _Any = None, on_logout: _Any = None, transparent_proxy: _Any = None, open_status_page: _Any = None, advertise: _Any = None, advertise_url: _Any = None, advertise_interval: _Any = None, advertise_timeout: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/user/profile/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, address_pool=address_pool, session_timeout=session_timeout, idle_timeout=idle_timeout, keepalive_timeout=keepalive_timeout, status_autorefresh=status_autorefresh, shared_users=shared_users, add_mac_cookie=add_mac_cookie, mac_cookie_timeout=mac_cookie_timeout, rate_limit=rate_limit, insert_queue_before=insert_queue_before, parent_queue=parent_queue, queue_type=queue_type, address_list=address_list, incoming_filter=incoming_filter, outgoing_filter=outgoing_filter, incoming_packet_mark=incoming_packet_mark, outgoing_packet_mark=outgoing_packet_mark, on_login=on_login, on_logout=on_logout, transparent_proxy=transparent_proxy, open_status_page=open_status_page, advertise=advertise, advertise_url=advertise_url, advertise_interval=advertise_interval, advertise_timeout=advertise_timeout, **kwargs)
