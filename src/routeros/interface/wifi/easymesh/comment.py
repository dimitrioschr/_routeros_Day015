"""RouterOS CLI command ``/interface/wifi/easymesh/comment``.

Built-in ``comment`` verb for menu ``/interface/wifi/easymesh``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/easymesh/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, enabled: _Any = None, role: _Any = None, bridge: _Any = None, bhaul_configuration: _Any = None, fhaul_configurations: _Any = None, dpp_onboarding: _Any = None, bhaul_ssid: _Any = None, bhaul_passphrase: _Any = None, bhaul_authentication_types: _Any = None, bhaul_encryption: _Any = None, agent_state: _Any = None, decrypt_failure_counter: _Any = None, decrypt_failure_counter_threshold: _Any = None, dpp_pmkid: _Any = None, dpp_connector: _Any = None, dpp_ppkey: _Any = None, dpp_priv_proto_key: _Any = None, dpp_csign: _Any = None, network: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/easymesh/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, role=role, bridge=bridge, bhaul_configuration=bhaul_configuration, fhaul_configurations=fhaul_configurations, dpp_onboarding=dpp_onboarding, bhaul_ssid=bhaul_ssid, bhaul_passphrase=bhaul_passphrase, bhaul_authentication_types=bhaul_authentication_types, bhaul_encryption=bhaul_encryption, agent_state=agent_state, decrypt_failure_counter=decrypt_failure_counter, decrypt_failure_counter_threshold=decrypt_failure_counter_threshold, dpp_pmkid=dpp_pmkid, dpp_connector=dpp_connector, dpp_ppkey=dpp_ppkey, dpp_priv_proto_key=dpp_priv_proto_key, dpp_csign=dpp_csign, network=network, **kwargs)
