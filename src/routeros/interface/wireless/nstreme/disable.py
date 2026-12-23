"""RouterOS CLI command ``/interface/wireless/nstreme/disable``.

Built-in ``disable`` verb for menu ``/interface/wireless/nstreme``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/nstreme/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, enable_nstreme: _Any = None, enable_polling: _Any = None, disable_csma: _Any = None, framer_policy: _Any = None, framer_limit: _Any = None, name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/nstreme/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enable_nstreme=enable_nstreme, enable_polling=enable_polling, disable_csma=disable_csma, framer_policy=framer_policy, framer_limit=framer_limit, name=name, **kwargs)
