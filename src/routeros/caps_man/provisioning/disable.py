"""RouterOS CLI command ``/caps-man/provisioning/disable``.

Built-in ``disable`` verb for menu ``/caps-man/provisioning``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/provisioning/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, radio_mac: _Any = None, hw_supported_modes: _Any = None, identity_regexp: _Any = None, common_name_regexp: _Any = None, ip_address_ranges: _Any = None, action: _Any = None, master_configuration: _Any = None, slave_configurations: _Any = None, name_format: _Any = None, name_prefix: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/provisioning/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, radio_mac=radio_mac, hw_supported_modes=hw_supported_modes, identity_regexp=identity_regexp, common_name_regexp=common_name_regexp, ip_address_ranges=ip_address_ranges, action=action, master_configuration=master_configuration, slave_configurations=slave_configurations, name_format=name_format, name_prefix=name_prefix, **kwargs)
