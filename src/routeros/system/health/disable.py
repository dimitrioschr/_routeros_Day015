"""RouterOS CLI command ``/system/health/disable``.

Built-in ``disable`` verb for menu ``/system/health``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/health/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, state_after_reboot: _Any = None, core: _Any = None, _3_3v: _Any = None, _5v: _Any = None, _12v: _Any = None, lm87_temp: _Any = None, cpu_temp: _Any = None, board_temp: _Any = None, voltage1: _Any = None, voltage2: _Any = None, voltage3: _Any = None, voltage4: _Any = None, voltage5: _Any = None, voltage6: _Any = None, voltage7: _Any = None, voltage8: _Any = None, voltage9: _Any = None, voltage10: _Any = None, temp1: _Any = None, temp2: _Any = None, temp3: _Any = None, fan1: _Any = None, fan2: _Any = None, fan3: _Any = None, state: _Any = None, name: _Any = None, value: _Any = None, type: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/health/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, state_after_reboot=state_after_reboot, core=core, _3_3v=_3_3v, _5v=_5v, _12v=_12v, lm87_temp=lm87_temp, cpu_temp=cpu_temp, board_temp=board_temp, voltage1=voltage1, voltage2=voltage2, voltage3=voltage3, voltage4=voltage4, voltage5=voltage5, voltage6=voltage6, voltage7=voltage7, voltage8=voltage8, voltage9=voltage9, voltage10=voltage10, temp1=temp1, temp2=temp2, temp3=temp3, fan1=fan1, fan2=fan2, fan3=fan3, state=state, name=name, value=value, type=type, **kwargs)
