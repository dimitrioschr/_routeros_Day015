"""RouterOS CLI command ``/ip/hotspot/profile/disable``.

Built-in ``disable`` verb for menu ``/ip/hotspot/profile``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/profile/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, hotspot_address: _Any = None, dns_name: _Any = None, html_directory: _Any = None, html_directory_override: _Any = None, install_hotspot_queue: _Any = None, rate_limit: _Any = None, http_proxy: _Any = None, smtp_server: _Any = None, login_by: _Any = None, mac_auth_mode: _Any = None, mac_auth_password: _Any = None, http_cookie_lifetime: _Any = None, ssl_certificate: _Any = None, split_user_domain: _Any = None, trial_uptime_limit: _Any = None, trial_uptime_reset: _Any = None, trial_user_profile: _Any = None, use_radius: _Any = None, radius_accounting: _Any = None, radius_interim_update: _Any = None, nas_port_type: _Any = None, radius_default_domain: _Any = None, radius_location_id: _Any = None, radius_location_name: _Any = None, radius_mac_format: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/profile/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, hotspot_address=hotspot_address, dns_name=dns_name, html_directory=html_directory, html_directory_override=html_directory_override, install_hotspot_queue=install_hotspot_queue, rate_limit=rate_limit, http_proxy=http_proxy, smtp_server=smtp_server, login_by=login_by, mac_auth_mode=mac_auth_mode, mac_auth_password=mac_auth_password, http_cookie_lifetime=http_cookie_lifetime, ssl_certificate=ssl_certificate, split_user_domain=split_user_domain, trial_uptime_limit=trial_uptime_limit, trial_uptime_reset=trial_uptime_reset, trial_user_profile=trial_user_profile, use_radius=use_radius, radius_accounting=radius_accounting, radius_interim_update=radius_interim_update, nas_port_type=nas_port_type, radius_default_domain=radius_default_domain, radius_location_id=radius_location_id, radius_location_name=radius_location_name, radius_mac_format=radius_mac_format, **kwargs)
