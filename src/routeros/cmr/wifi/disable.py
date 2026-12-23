"""RouterOS CLI command ``/cmr/wifi/disable``.

Built-in ``disable`` verb for menu ``/cmr/wifi``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/wifi/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, labels: _Any = None, vlan_id: _Any = None, mlo: _Any = None, ssid: _Any = None, mode: _Any = None, hide_ssid: _Any = None, beacon_interval: _Any = None, dtim_period: _Any = None, multicast_enhance: _Any = None, qos_classifier: _Any = None, station_roaming: _Any = None, max_clients: _Any = None, hw_protection_mode: _Any = None, security_encryption: _Any = None, security_group_encryption: _Any = None, security_group_key_update: _Any = None, security_passphrase: _Any = None, security_multi_passphrase_group: _Any = None, security_disable_pmkid: _Any = None, security_management_protection: _Any = None, security_beacon_protection: _Any = None, security_management_encryption: _Any = None, security_wps: _Any = None, security_dh_groups: _Any = None, security_sae_anti_clogging_threshold: _Any = None, security_sae_max_failure_rate: _Any = None, security_sae_pwe: _Any = None, security_owe_transition_interface: _Any = None, security_eap_methods: _Any = None, security_eap_certificate_mode: _Any = None, security_eap_tls_certificate: _Any = None, security_eap_username: _Any = None, security_eap_anonymous_identity: _Any = None, security_eap_password: _Any = None, security_eap_accounting: _Any = None, security_ft: _Any = None, security_ft_mobility_domain: _Any = None, security_ft_over_ds: _Any = None, security_ft_reassociation_deadline: _Any = None, security_ft_nas_identifier: _Any = None, security_ft_r0_key_lifetime: _Any = None, security_ft_preserve_vlanid: _Any = None, security_connect_group: _Any = None, security_connect_priority: _Any = None, security_authentication_types: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/wifi/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, labels=labels, vlan_id=vlan_id, mlo=mlo, ssid=ssid, mode=mode, hide_ssid=hide_ssid, beacon_interval=beacon_interval, dtim_period=dtim_period, multicast_enhance=multicast_enhance, qos_classifier=qos_classifier, station_roaming=station_roaming, max_clients=max_clients, hw_protection_mode=hw_protection_mode, security_encryption=security_encryption, security_group_encryption=security_group_encryption, security_group_key_update=security_group_key_update, security_passphrase=security_passphrase, security_multi_passphrase_group=security_multi_passphrase_group, security_disable_pmkid=security_disable_pmkid, security_management_protection=security_management_protection, security_beacon_protection=security_beacon_protection, security_management_encryption=security_management_encryption, security_wps=security_wps, security_dh_groups=security_dh_groups, security_sae_anti_clogging_threshold=security_sae_anti_clogging_threshold, security_sae_max_failure_rate=security_sae_max_failure_rate, security_sae_pwe=security_sae_pwe, security_owe_transition_interface=security_owe_transition_interface, security_eap_methods=security_eap_methods, security_eap_certificate_mode=security_eap_certificate_mode, security_eap_tls_certificate=security_eap_tls_certificate, security_eap_username=security_eap_username, security_eap_anonymous_identity=security_eap_anonymous_identity, security_eap_password=security_eap_password, security_eap_accounting=security_eap_accounting, security_ft=security_ft, security_ft_mobility_domain=security_ft_mobility_domain, security_ft_over_ds=security_ft_over_ds, security_ft_reassociation_deadline=security_ft_reassociation_deadline, security_ft_nas_identifier=security_ft_nas_identifier, security_ft_r0_key_lifetime=security_ft_r0_key_lifetime, security_ft_preserve_vlanid=security_ft_preserve_vlanid, security_connect_group=security_connect_group, security_connect_priority=security_connect_priority, security_authentication_types=security_authentication_types, **kwargs)
