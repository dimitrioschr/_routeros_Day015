"""RouterOS CLI command ``/user-manager/session/close-session``.

Sends a disconnect request for the session to the router. The router must accept it: /radius/incoming/set accept=yes.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/session/close-session'
__all__ = ['close_session']


def close_session(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/session/close-session``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
