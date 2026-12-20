"""RouterOS CLI command ``/tool/e-mail/send``.

Sends one email message through the SMTP server in /tool/e-mail. Parameters given to the command override the server settings for this message. The result shows in last-status of /tool/e-mail. See Email.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/e-mail/send'
__all__ = ['send']


def send(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/e-mail/send``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
