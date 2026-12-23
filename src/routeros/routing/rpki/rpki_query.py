"""RouterOS CLI command ``/routing/rpki/rpki-query``.

Lists the ROAs of an RPKI group that cover a prefix: the ROA prefix, its maximum length and its origin AS. See RPKI.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/rpki/rpki-query'
__all__ = ['rpki_query']


@_command(__routeros_path__)
def rpki_query(*args: _Any, group: _Any = None, prefix: _Any = None, exact: _Any = None, results: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/rpki/rpki-query``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, group=group, prefix=prefix, exact=exact, results=results, **kwargs)
