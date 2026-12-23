"""RouterOS CLI command ``/ip/proxy/clear-cache``.

Deletes all objects from the cache of the web proxy. Changing any setting in /ip/proxy also clears the cache. For an overview of caching, see Web Proxy.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/proxy/clear-cache'
__all__ = ['clear_cache']


@_command(__routeros_path__)
def clear_cache(*args: _Any, enabled: _Any = None, src_address: _Any = None, port: _Any = None, anonymous: _Any = None, parent_proxy: _Any = None, parent_proxy_port: _Any = None, cache_administrator: _Any = None, max_cache_size: _Any = None, max_cache_object_size: _Any = None, cache_on_disk: _Any = None, max_client_connections: _Any = None, max_server_connections: _Any = None, max_fresh_time: _Any = None, serialize_connections: _Any = None, always_from_cache: _Any = None, cache_hit_dscp: _Any = None, cache_path: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/proxy/clear-cache``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, src_address=src_address, port=port, anonymous=anonymous, parent_proxy=parent_proxy, parent_proxy_port=parent_proxy_port, cache_administrator=cache_administrator, max_cache_size=max_cache_size, max_cache_object_size=max_cache_object_size, cache_on_disk=cache_on_disk, max_client_connections=max_client_connections, max_server_connections=max_server_connections, max_fresh_time=max_fresh_time, serialize_connections=serialize_connections, always_from_cache=always_from_cache, cache_hit_dscp=cache_hit_dscp, cache_path=cache_path, **kwargs)
