"""RouterOS CLI command ``/system/gps/monitor``.

RouterOS command reference for /system/gps/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/gps/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, date_and_time: _Any = None, latitude: _Any = None, longitude: _Any = None, altitude: _Any = None, speed: _Any = None, destination_bearing: _Any = None, true_bearing: _Any = None, magnetic_bearing: _Any = None, valid: _Any = None, satellites: _Any = None, fix_quality: _Any = None, horizontal_dilution: _Any = None, data_age: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/gps/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, date_and_time=date_and_time, latitude=latitude, longitude=longitude, altitude=altitude, speed=speed, destination_bearing=destination_bearing, true_bearing=true_bearing, magnetic_bearing=magnetic_bearing, valid=valid, satellites=satellites, fix_quality=fix_quality, horizontal_dilution=horizontal_dilution, data_age=data_age, **kwargs)
