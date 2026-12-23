"""RouterOS CLI command ``/interface/wifi/provisioning/comment``.

Built-in ``comment`` verb for menu ``/interface/wifi/provisioning``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/provisioning/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, radio_mac: _Any = None, identity_regexp: _Any = None, common_name_regexp: _Any = None, address_ranges: _Any = None, supported_bands: _Any = None, supported_hw_caps: _Any = None, action: _Any = None, master_configuration: _Any = None, slave_configurations: _Any = None, multi_link_mode: _Any = None, name_format: _Any = None, slave_name_format: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/provisioning/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, radio_mac=radio_mac, identity_regexp=identity_regexp, common_name_regexp=common_name_regexp, address_ranges=address_ranges, supported_bands=supported_bands, supported_hw_caps=supported_hw_caps, action=action, master_configuration=master_configuration, slave_configurations=slave_configurations, multi_link_mode=multi_link_mode, name_format=name_format, slave_name_format=slave_name_format, **kwargs)
