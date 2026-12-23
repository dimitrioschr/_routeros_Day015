"""RouterOS CLI command ``/system/ssh-exec``.

The ssh-exec command is a non-interactive SSH command, allowing you to execute commands remotely on a device through scripts and scheduler.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ssh-exec'
__all__ = ['ssh_exec']


@_command(__routeros_path__)
def ssh_exec(*args: _Any, address: _Any = None, command: _Any = None, user: _Any = None, password: _Any = None, port: _Any = None, known_hosts_ignore: _Any = None, src_address: _Any = None, vrf: _Any = None, output_to_file: _Any = None, exit_code: _Any = None, output: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ssh-exec``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, command=command, user=user, password=password, port=port, known_hosts_ignore=known_hosts_ignore, src_address=src_address, vrf=vrf, output_to_file=output_to_file, exit_code=exit_code, output=output, **kwargs)
