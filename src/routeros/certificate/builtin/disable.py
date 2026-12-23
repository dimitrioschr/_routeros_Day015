"""RouterOS CLI command ``/certificate/builtin/disable``.

Built-in ``disable`` verb for menu ``/certificate/builtin``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/builtin/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, common_name: _Any = None, organization: _Any = None, unit: _Any = None, locality: _Any = None, state: _Any = None, country: _Any = None, subject_alt_name: _Any = None, key_size: _Any = None, key_usage: _Any = None, days_valid: _Any = None, issuer: _Any = None, key_type: _Any = None, invalid_before: _Any = None, invalid_after: _Any = None, serial_number: _Any = None, akid: _Any = None, skid: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/builtin/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, common_name=common_name, organization=organization, unit=unit, locality=locality, state=state, country=country, subject_alt_name=subject_alt_name, key_size=key_size, key_usage=key_usage, days_valid=days_valid, issuer=issuer, key_type=key_type, invalid_before=invalid_before, invalid_after=invalid_after, serial_number=serial_number, akid=akid, skid=skid, **kwargs)
