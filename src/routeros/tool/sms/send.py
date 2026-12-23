"""RouterOS CLI command ``/tool/sms/send``.

RouterOS command reference for /tool/sms/send.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/sms/send'
__all__ = ['send']


@_command(__routeros_path__)
def send(*args: _Any, port: _Any = None, channel: _Any = None, phone_number: _Any = None, smsc: _Any = None, message: _Any = None, type: _Any = None, status_report_request: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/sms/send``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, port=port, channel=channel, phone_number=phone_number, smsc=smsc, message=message, type=type, status_report_request=status_report_request, **kwargs)
