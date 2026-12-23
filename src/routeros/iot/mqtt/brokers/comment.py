"""RouterOS CLI command ``/iot/mqtt/brokers/comment``.

Built-in ``comment`` verb for menu ``/iot/mqtt/brokers``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/mqtt/brokers/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, address: _Any = None, port: _Any = None, ssl: _Any = None, client_id: _Any = None, username: _Any = None, password: _Any = None, will_topic: _Any = None, will_message: _Any = None, will_qos: _Any = None, will_retain: _Any = None, certificate: _Any = None, auto_connect: _Any = None, keep_alive: _Any = None, parallel_scripts_limit: _Any = None, connected: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/mqtt/brokers/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, address=address, port=port, ssl=ssl, client_id=client_id, username=username, password=password, will_topic=will_topic, will_message=will_message, will_qos=will_qos, will_retain=will_retain, certificate=certificate, auto_connect=auto_connect, keep_alive=keep_alive, parallel_scripts_limit=parallel_scripts_limit, connected=connected, **kwargs)
