"""RouterOS CLI command ``/routing/pimsm/instance/disable``.

Built-in ``disable`` verb for menu ``/routing/pimsm/instance``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/pimsm/instance/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, vrf: _Any = None, name: _Any = None, afi: _Any = None, switch_to_spt: _Any = None, switch_to_spt_interval: _Any = None, switch_to_spt_bytes: _Any = None, crp_advertise_contained: _Any = None, bsm_forward_back: _Any = None, rp_hash_mask_length: _Any = None, rp_static_override: _Any = None, ssm_range: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/pimsm/instance/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, vrf=vrf, name=name, afi=afi, switch_to_spt=switch_to_spt, switch_to_spt_interval=switch_to_spt_interval, switch_to_spt_bytes=switch_to_spt_bytes, crp_advertise_contained=crp_advertise_contained, bsm_forward_back=bsm_forward_back, rp_hash_mask_length=rp_hash_mask_length, rp_static_override=rp_static_override, ssm_range=ssm_range, **kwargs)
