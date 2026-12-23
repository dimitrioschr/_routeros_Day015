"""RouterOS CLI command ``/routing/rpki/rpki-check``.

Checks a prefix and an origin AS against the ROA data of an RPKI group (prefix origin validation) and prints the state. See RPKI.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/rpki/rpki-check'
__all__ = ['rpki_check']


@_command(__routeros_path__)
def rpki_check(*args: _Any, prefix: _Any = None, group: _Any = None, origin_as: _Any = None, result: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/rpki/rpki-check``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, prefix=prefix, group=group, origin_as=origin_as, result=result, **kwargs)
