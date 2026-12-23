"""RouterOS CLI command ``/interface/wireless/security-profiles/disable``.

Built-in ``disable`` verb for menu ``/interface/wireless/security-profiles``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/security-profiles/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, mode: _Any = None, authentication_types: _Any = None, unicast_ciphers: _Any = None, group_ciphers: _Any = None, wpa_pre_shared_key: _Any = None, wpa2_pre_shared_key: _Any = None, supplicant_identity: _Any = None, eap_methods: _Any = None, tls_mode: _Any = None, tls_certificate: _Any = None, mschapv2_username: _Any = None, mschapv2_password: _Any = None, disable_pmkid: _Any = None, static_algo_0: _Any = None, static_key_0: _Any = None, static_algo_1: _Any = None, static_key_1: _Any = None, static_algo_2: _Any = None, static_key_2: _Any = None, static_algo_3: _Any = None, static_key_3: _Any = None, static_transmit_key: _Any = None, static_sta_private_algo: _Any = None, static_sta_private_key: _Any = None, radius_mac_authentication: _Any = None, radius_mac_accounting: _Any = None, radius_eap_accounting: _Any = None, interim_update: _Any = None, radius_mac_format: _Any = None, radius_mac_mode: _Any = None, radius_called_format: _Any = None, radius_mac_caching: _Any = None, group_key_update: _Any = None, management_protection: _Any = None, management_protection_key: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/security-profiles/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mode=mode, authentication_types=authentication_types, unicast_ciphers=unicast_ciphers, group_ciphers=group_ciphers, wpa_pre_shared_key=wpa_pre_shared_key, wpa2_pre_shared_key=wpa2_pre_shared_key, supplicant_identity=supplicant_identity, eap_methods=eap_methods, tls_mode=tls_mode, tls_certificate=tls_certificate, mschapv2_username=mschapv2_username, mschapv2_password=mschapv2_password, disable_pmkid=disable_pmkid, static_algo_0=static_algo_0, static_key_0=static_key_0, static_algo_1=static_algo_1, static_key_1=static_key_1, static_algo_2=static_algo_2, static_key_2=static_key_2, static_algo_3=static_algo_3, static_key_3=static_key_3, static_transmit_key=static_transmit_key, static_sta_private_algo=static_sta_private_algo, static_sta_private_key=static_sta_private_key, radius_mac_authentication=radius_mac_authentication, radius_mac_accounting=radius_mac_accounting, radius_eap_accounting=radius_eap_accounting, interim_update=interim_update, radius_mac_format=radius_mac_format, radius_mac_mode=radius_mac_mode, radius_called_format=radius_called_format, radius_mac_caching=radius_mac_caching, group_key_update=group_key_update, management_protection=management_protection, management_protection_key=management_protection_key, **kwargs)
