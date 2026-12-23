"""RouterOS CLI command ``/app/settings/remove-certificate``.

Removes the certificate used for app HTTPS URLs.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'app/settings/remove-certificate'
__all__ = ['remove_certificate']


@_command(__routeros_path__)
def remove_certificate(*args: _Any, disk: _Any = None, router_ip: _Any = None, lan_bridge: _Any = None, media_path: _Any = None, download_path: _Any = None, show_in_webfig: _Any = None, auto_update: _Any = None, registry_mirrors: _Any = None, app_store_urls: _Any = None, assumed_router_ip: _Any = None, assumed_lan_bridge: _Any = None, assumed_media_path: _Any = None, assumed_download_path: _Any = None, certificate_status: _Any = None, certificate: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/app/settings/remove-certificate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, disk=disk, router_ip=router_ip, lan_bridge=lan_bridge, media_path=media_path, download_path=download_path, show_in_webfig=show_in_webfig, auto_update=auto_update, registry_mirrors=registry_mirrors, app_store_urls=app_store_urls, assumed_router_ip=assumed_router_ip, assumed_lan_bridge=assumed_lan_bridge, assumed_media_path=assumed_media_path, assumed_download_path=assumed_download_path, certificate_status=certificate_status, certificate=certificate, **kwargs)
