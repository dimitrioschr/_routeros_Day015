"""RouterOS CLI command ``/disk/nvme-discover``.

RouterOS command reference for /disk/nvme-discover.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/nvme-discover'
__all__ = ['nvme_discover']


@_command(__routeros_path__)
def nvme_discover(*args: _Any, address: _Any = None, port: _Any = None, host_name: _Any = None, nqn: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/nvme-discover``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, port=port, host_name=host_name, nqn=nqn, **kwargs)
