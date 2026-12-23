"""RouterOS CLI command ``/ip/ipsec/identity/disable``.

Built-in ``disable`` verb for menu ``/ip/ipsec/identity``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/identity/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, peer: _Any = None, auth_method: _Any = None, eap_methods: _Any = None, mode_config: _Any = None, notrack_chain: _Any = None, my_id: _Any = None, remote_id: _Any = None, match_by: _Any = None, key: _Any = None, remote_key: _Any = None, secret: _Any = None, certificate: _Any = None, remote_certificate: _Any = None, username: _Any = None, password: _Any = None, generate_policy: _Any = None, policy_template_group: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/identity/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, peer=peer, auth_method=auth_method, eap_methods=eap_methods, mode_config=mode_config, notrack_chain=notrack_chain, my_id=my_id, remote_id=remote_id, match_by=match_by, key=key, remote_key=remote_key, secret=secret, certificate=certificate, remote_certificate=remote_certificate, username=username, password=password, generate_policy=generate_policy, policy_template_group=policy_template_group, **kwargs)
