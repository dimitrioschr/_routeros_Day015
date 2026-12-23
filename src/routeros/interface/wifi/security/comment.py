"""RouterOS CLI command ``/interface/wifi/security/comment``.

Built-in ``comment`` verb for menu ``/interface/wifi/security``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/security/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, authentication_types: _Any = None, encryption: _Any = None, group_encryption: _Any = None, group_key_update: _Any = None, passphrase: _Any = None, multi_passphrase_group: _Any = None, disable_pmkid: _Any = None, management_protection: _Any = None, beacon_protection: _Any = None, management_encryption: _Any = None, wps: _Any = None, dh_groups: _Any = None, sae_anti_clogging_threshold: _Any = None, sae_max_failure_rate: _Any = None, sae_pwe: _Any = None, owe_transition_interface: _Any = None, eap_methods: _Any = None, eap_certificate_mode: _Any = None, eap_tls_certificate: _Any = None, eap_username: _Any = None, eap_anonymous_identity: _Any = None, eap_password: _Any = None, eap_accounting: _Any = None, ft: _Any = None, ft_mobility_domain: _Any = None, ft_over_ds: _Any = None, ft_reassociation_deadline: _Any = None, ft_nas_identifier: _Any = None, ft_r0_key_lifetime: _Any = None, ft_preserve_vlanid: _Any = None, connect_group: _Any = None, connect_priority: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/security/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, authentication_types=authentication_types, encryption=encryption, group_encryption=group_encryption, group_key_update=group_key_update, passphrase=passphrase, multi_passphrase_group=multi_passphrase_group, disable_pmkid=disable_pmkid, management_protection=management_protection, beacon_protection=beacon_protection, management_encryption=management_encryption, wps=wps, dh_groups=dh_groups, sae_anti_clogging_threshold=sae_anti_clogging_threshold, sae_max_failure_rate=sae_max_failure_rate, sae_pwe=sae_pwe, owe_transition_interface=owe_transition_interface, eap_methods=eap_methods, eap_certificate_mode=eap_certificate_mode, eap_tls_certificate=eap_tls_certificate, eap_username=eap_username, eap_anonymous_identity=eap_anonymous_identity, eap_password=eap_password, eap_accounting=eap_accounting, ft=ft, ft_mobility_domain=ft_mobility_domain, ft_over_ds=ft_over_ds, ft_reassociation_deadline=ft_reassociation_deadline, ft_nas_identifier=ft_nas_identifier, ft_r0_key_lifetime=ft_r0_key_lifetime, ft_preserve_vlanid=ft_preserve_vlanid, connect_group=connect_group, connect_priority=connect_priority, **kwargs)
