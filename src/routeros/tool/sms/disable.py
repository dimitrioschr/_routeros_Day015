"""RouterOS CLI command ``/tool/sms/disable``.

Built-in ``disable`` verb for menu ``/tool/sms``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/sms/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, receive_enabled: _Any = None, port: _Any = None, channel: _Any = None, secret: _Any = None, allowed_number: _Any = None, sim_pin: _Any = None, sms_storage: _Any = None, polling: _Any = None, remove_sent_sms_after_send: _Any = None, status: _Any = None, last_ussd: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/sms/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, receive_enabled=receive_enabled, port=port, channel=channel, secret=secret, allowed_number=allowed_number, sim_pin=sim_pin, sms_storage=sms_storage, polling=polling, remove_sent_sms_after_send=remove_sent_sms_after_send, status=status, last_ussd=last_ussd, **kwargs)
