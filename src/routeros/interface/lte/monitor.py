"""RouterOS CLI command ``/interface/lte/monitor``.

RouterOS command reference for /interface/lte/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/lte/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, status: _Any = None, pin_status: _Any = None, registration_status: _Any = None, functionality: _Any = None, manufacturer: _Any = None, model: _Any = None, revision: _Any = None, current_operator: _Any = None, roaming: _Any = None, psc: _Any = None, lac: _Any = None, current_cellid: _Any = None, enb_id: _Any = None, sector_id: _Any = None, phy_cellid: _Any = None, data_class: _Any = None, session_uptime: _Any = None, imei: _Any = None, imsi: _Any = None, iccid: _Any = None, subscriber_number: _Any = None, earfcn: _Any = None, primary_band: _Any = None, ca_band: _Any = None, ul_ca_band: _Any = None, frame_error_rate: _Any = None, dl_modulation: _Any = None, dl_mimo: _Any = None, cqi: _Any = None, ri: _Any = None, mcs: _Any = None, ecio: _Any = None, rscp: _Any = None, rssi: _Any = None, rsrp: _Any = None, rsrq: _Any = None, sinr: _Any = None, nr_dl_modulation: _Any = None, nr_rsrp: _Any = None, nr_rsrq: _Any = None, nr_sinr: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/lte/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, status=status, pin_status=pin_status, registration_status=registration_status, functionality=functionality, manufacturer=manufacturer, model=model, revision=revision, current_operator=current_operator, roaming=roaming, psc=psc, lac=lac, current_cellid=current_cellid, enb_id=enb_id, sector_id=sector_id, phy_cellid=phy_cellid, data_class=data_class, session_uptime=session_uptime, imei=imei, imsi=imsi, iccid=iccid, subscriber_number=subscriber_number, earfcn=earfcn, primary_band=primary_band, ca_band=ca_band, ul_ca_band=ul_ca_band, frame_error_rate=frame_error_rate, dl_modulation=dl_modulation, dl_mimo=dl_mimo, cqi=cqi, ri=ri, mcs=mcs, ecio=ecio, rscp=rscp, rssi=rssi, rsrp=rsrp, rsrq=rsrq, sinr=sinr, nr_dl_modulation=nr_dl_modulation, nr_rsrp=nr_rsrp, nr_rsrq=nr_rsrq, nr_sinr=nr_sinr, **kwargs)
