"""RouterOS CLI command ``/system/logging/action/disable``.

Built-in ``disable`` verb for menu ``/system/logging/action``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/logging/action/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, target: _Any = None, memory_lines: _Any = None, memory_stop_on_full: _Any = None, disk_file_name: _Any = None, disk_lines_per_file: _Any = None, disk_file_count: _Any = None, disk_stop_on_full: _Any = None, remote: _Any = None, remote_port: _Any = None, src_address: _Any = None, remote_log_format: _Any = None, remote_protocol: _Any = None, check_certificate: _Any = None, cef_event_delimiter: _Any = None, syslog_time_format: _Any = None, syslog_facility: _Any = None, syslog_severity: _Any = None, email_to: _Any = None, email_cc: _Any = None, email_start_tls: _Any = None, remember: _Any = None, add_topics_string: _Any = None, script: _Any = None, vrf: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/logging/action/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, target=target, memory_lines=memory_lines, memory_stop_on_full=memory_stop_on_full, disk_file_name=disk_file_name, disk_lines_per_file=disk_lines_per_file, disk_file_count=disk_file_count, disk_stop_on_full=disk_stop_on_full, remote=remote, remote_port=remote_port, src_address=src_address, remote_log_format=remote_log_format, remote_protocol=remote_protocol, check_certificate=check_certificate, cef_event_delimiter=cef_event_delimiter, syslog_time_format=syslog_time_format, syslog_facility=syslog_facility, syslog_severity=syslog_severity, email_to=email_to, email_cc=email_cc, email_start_tls=email_start_tls, remember=remember, add_topics_string=add_topics_string, script=script, vrf=vrf, **kwargs)
