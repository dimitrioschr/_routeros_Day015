"""RouterOS CLI command ``/cmr/device/run-script``.

Runs a single-line RouterOS script on each selected device and shows the status and the output of each device. Select the devices with numbers or labels. Without a selection the command fails with "numbers and/or...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/device/run-script'
__all__ = ['run_script']


@_command(__routeros_path__)
def run_script(*args: _Any, script: _Any = None, labels: _Any = None, order: _Any = None, strategy: _Any = None, fail_policy: _Any = None, timeout: _Any = None, device: _Any = None, status: _Any = None, output: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/device/run-script``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, script=script, labels=labels, order=order, strategy=strategy, fail_policy=fail_policy, timeout=timeout, device=device, status=status, output=output, **kwargs)
