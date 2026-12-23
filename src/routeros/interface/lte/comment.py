"""RouterOS CLI command ``/interface/lte/comment``.

Built-in ``comment`` verb for menu ``/interface/lte``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/lte/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, mtu: _Any = None, master: _Any = None, pin: _Any = None, apn_profiles: _Any = None, apn_profile: _Any = None, modem_init: _Any = None, operator: _Any = None, allow_roaming: _Any = None, sms_read: _Any = None, sms_protocol: _Any = None, network_mode: _Any = None, band: _Any = None, nr_band: _Any = None, default_name: _Any = None, advertised_mtu: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/lte/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, master=master, pin=pin, apn_profiles=apn_profiles, apn_profile=apn_profile, modem_init=modem_init, operator=operator, allow_roaming=allow_roaming, sms_read=sms_read, sms_protocol=sms_protocol, network_mode=network_mode, band=band, nr_band=nr_band, default_name=default_name, advertised_mtu=advertised_mtu, **kwargs)
