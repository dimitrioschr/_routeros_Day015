"""RouterOS CLI command ``/ip/proxy/reset-html``.

Writes the default template of the proxy's error page to the file webproxy/error.html on the router and replaces a changed copy. The proxy builds its error pages, for example the page for a request denied by...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/proxy/reset-html'
__all__ = ['reset_html']


def reset_html(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/proxy/reset-html``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
