"""RouterOS CLI command ``/tool/sms/inbox/comment``.

Built-in ``comment`` verb for menu ``/tool/sms/inbox``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/sms/inbox/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, source: _Any = None, phone: _Any = None, type: _Any = None, timestamp: _Any = None, message: _Any = None, pdu: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/sms/inbox/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, source=source, phone=phone, type=type, timestamp=timestamp, message=message, pdu=pdu, **kwargs)
