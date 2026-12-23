"""RouterOS CLI command ``/interface/wifi/capsman/remote-cap/set-identity``.

Sets the system identity of the selected CAPs. The CAP keeps its connection; interface names made with %I keep the old identity until the CAP is provisioned again.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/capsman/remote-cap/set-identity'
__all__ = ['set_identity']


@_command(__routeros_path__)
def set_identity(*args: _Any, name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/capsman/remote-cap/set-identity``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, **kwargs)
