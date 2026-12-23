"""RouterOS CLI command ``/user-manager/user/generate-voucher``.

Writes the names and passwords of the given users to a file in um5files/PRIVATE/GENERATED/vouchers, from a template.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/user/generate-voucher'
__all__ = ['generate_voucher']


@_command(__routeros_path__)
def generate_voucher(*args: _Any, voucher_template: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/user/generate-voucher``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, voucher_template=voucher_template, **kwargs)
