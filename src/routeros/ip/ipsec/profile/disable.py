"""RouterOS CLI command ``/ip/ipsec/profile/disable``.

Built-in ``disable`` verb for menu ``/ip/ipsec/profile``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/profile/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, hash_algorithm: _Any = None, prf_algorithm: _Any = None, enc_algorithm: _Any = None, dh_group: _Any = None, lifetime: _Any = None, lifebytes: _Any = None, proposal_check: _Any = None, nat_traversal: _Any = None, ppk: _Any = None, dpd_interval: _Any = None, dpd_maximum_failures: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/profile/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, hash_algorithm=hash_algorithm, prf_algorithm=prf_algorithm, enc_algorithm=enc_algorithm, dh_group=dh_group, lifetime=lifetime, lifebytes=lifebytes, proposal_check=proposal_check, nat_traversal=nat_traversal, ppk=ppk, dpd_interval=dpd_interval, dpd_maximum_failures=dpd_maximum_failures, **kwargs)
