"""RouterOS CLI command ``/ip/kid-control/resume``.

Ends the pause of a profile: its devices follow the schedule again. See Kid Control.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/kid-control/resume'
__all__ = ['resume']


@_command(__routeros_path__)
def resume(*args: _Any, name: _Any = None, sun: _Any = None, mon: _Any = None, tue: _Any = None, wed: _Any = None, thu: _Any = None, fri: _Any = None, sat: _Any = None, rate_limit: _Any = None, tur_sun: _Any = None, tur_mon: _Any = None, tur_tue: _Any = None, tur_wed: _Any = None, tur_thu: _Any = None, tur_fri: _Any = None, tur_sat: _Any = None, pause_left: _Any = None, pause_till: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/kid-control/resume``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, sun=sun, mon=mon, tue=tue, wed=wed, thu=thu, fri=fri, sat=sat, rate_limit=rate_limit, tur_sun=tur_sun, tur_mon=tur_mon, tur_tue=tur_tue, tur_wed=tur_wed, tur_thu=tur_thu, tur_fri=tur_fri, tur_sat=tur_sat, pause_left=pause_left, pause_till=pause_till, **kwargs)
