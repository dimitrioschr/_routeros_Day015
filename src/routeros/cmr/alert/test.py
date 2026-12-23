"""RouterOS CLI command ``/cmr/alert/test``.

Runs the actions of the alert rule immediately, as if the rule had fired, with [placeholder] values in place of the real device data. Use it to verify that the actions work without waiting for a condition to appear...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/alert/test'
__all__ = ['test']


@_command(__routeros_path__)
def test(*args: _Any, name: _Any = None, labels: _Any = None, connected: _Any = None, cpu_above: _Any = None, cpu_below: _Any = None, hdd_above: _Any = None, hdd_below: _Any = None, mem_above: _Any = None, mem_below: _Any = None, health_above: _Any = None, health_below: _Any = None, health_value: _Any = None, interface_change: _Any = None, interface_type: _Any = None, upgrade_available: _Any = None, disconnected_more_than: _Any = None, upgrade_job_done: _Any = None, upgrade_done: _Any = None, unpaired_device_connected: _Any = None, rebooted: _Any = None, log_topics: _Any = None, log_regex: _Any = None, action_log: _Any = None, action_log_topics: _Any = None, action_log_prefix: _Any = None, action_script: _Any = None, action_script_vars: _Any = None, action_http_url: _Any = None, action_http_method: _Any = None, action_http_body: _Any = None, action_http_headers: _Any = None, reset_on_disconnect: _Any = None, severity: _Any = None, category: _Any = None, devices: _Any = None, devices_on: _Any = None, fired: _Any = None, action_failures: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/alert/test``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, labels=labels, connected=connected, cpu_above=cpu_above, cpu_below=cpu_below, hdd_above=hdd_above, hdd_below=hdd_below, mem_above=mem_above, mem_below=mem_below, health_above=health_above, health_below=health_below, health_value=health_value, interface_change=interface_change, interface_type=interface_type, upgrade_available=upgrade_available, disconnected_more_than=disconnected_more_than, upgrade_job_done=upgrade_job_done, upgrade_done=upgrade_done, unpaired_device_connected=unpaired_device_connected, rebooted=rebooted, log_topics=log_topics, log_regex=log_regex, action_log=action_log, action_log_topics=action_log_topics, action_log_prefix=action_log_prefix, action_script=action_script, action_script_vars=action_script_vars, action_http_url=action_http_url, action_http_method=action_http_method, action_http_body=action_http_body, action_http_headers=action_http_headers, reset_on_disconnect=reset_on_disconnect, severity=severity, category=category, devices=devices, devices_on=devices_on, fired=fired, action_failures=action_failures, **kwargs)
