"""RouterOS CLI command ``/interface/pppoe-server/server/comment``.

Built-in ``comment`` verb for menu ``/interface/pppoe-server/server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/pppoe-server/server/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, service_name: _Any = None, interface: _Any = None, max_mtu: _Any = None, max_mru: _Any = None, mrru: _Any = None, authentication: _Any = None, keepalive_timeout: _Any = None, one_session_per_host: _Any = None, max_sessions: _Any = None, pado_delay: _Any = None, default_profile: _Any = None, accept_empty_service: _Any = None, pppoe_over_vlan_range: _Any = None, accept_untagged: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/pppoe-server/server/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, service_name=service_name, interface=interface, max_mtu=max_mtu, max_mru=max_mru, mrru=mrru, authentication=authentication, keepalive_timeout=keepalive_timeout, one_session_per_host=one_session_per_host, max_sessions=max_sessions, pado_delay=pado_delay, default_profile=default_profile, accept_empty_service=accept_empty_service, pppoe_over_vlan_range=pppoe_over_vlan_range, accept_untagged=accept_untagged, **kwargs)
