"""RouterOS CLI command ``/iot/lora/traffic/disable``.

Built-in ``disable`` verb for menu ``/iot/lora/traffic``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/lora/traffic/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, time: _Any = None, gwid: _Any = None, msgtype: _Any = None, devaddr: _Any = None, mver: _Any = None, fcnt: _Any = None, type: _Any = None, netid: _Any = None, joineui: _Any = None, deveui: _Any = None, devnonce: _Any = None, joinnonce: _Any = None, freqhz: _Any = None, mod: _Any = None, band: _Any = None, datarate: _Any = None, coderate: _Any = None, ifchain: _Any = None, crc: _Any = None, txmode: _Any = None, counter: _Any = None, rfchain: _Any = None, rssi: _Any = None, snr: _Any = None, snrmin: _Any = None, snrmax: _Any = None, rxcrc: _Any = None, rfpow: _Any = None, invertpol: _Any = None, freq: _Any = None, preamblen: _Any = None, nocrc: _Any = None, noheader: _Any = None, size: _Any = None, data: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/lora/traffic/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, time=time, gwid=gwid, msgtype=msgtype, devaddr=devaddr, mver=mver, fcnt=fcnt, type=type, netid=netid, joineui=joineui, deveui=deveui, devnonce=devnonce, joinnonce=joinnonce, freqhz=freqhz, mod=mod, band=band, datarate=datarate, coderate=coderate, ifchain=ifchain, crc=crc, txmode=txmode, counter=counter, rfchain=rfchain, rssi=rssi, snr=snr, snrmin=snrmin, snrmax=snrmax, rxcrc=rxcrc, rfpow=rfpow, invertpol=invertpol, freq=freq, preamblen=preamblen, nocrc=nocrc, noheader=noheader, size=size, data=data, **kwargs)
