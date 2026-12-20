"""RouterOS CLI command ``/interface/ethernet/switch/l3hw-settings/advanced/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/switch/l3hw-settings/advanced``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/ethernet/switch/l3hw-settings/advanced/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/ethernet/switch/l3hw-settings/advanced/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
