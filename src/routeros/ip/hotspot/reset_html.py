"""RouterOS CLI command ``/ip/hotspot/reset-html``.

The /ip/hotspot/reset-html command writes the default pages to the HTML directory of a HotSpot server. It takes the name of the server, for example /ip/hotspot/reset-html hotspot1. Changes to the default page files...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/hotspot/reset-html'
__all__ = ['reset_html']


def reset_html(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/hotspot/reset-html``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
