"""RouterOS CLI command ``/interface/wifi/frequency-scan``.

Measures RF conditions on the channels of an interface: the number of networks, the load, the noise floor and the signal range per channel, to find less crowded frequencies. Takes the interface as the first argument,...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/frequency-scan'
__all__ = ['frequency_scan']


@_command(__routeros_path__)
def frequency_scan(*args: _Any, rounds: _Any = None, save_file: _Any = None, frequency: _Any = None, channel: _Any = None, networks: _Any = None, load: _Any = None, nf: _Any = None, max_signal: _Any = None, min_signal: _Any = None, srp_networks: _Any = None, srp_load: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/frequency-scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, rounds=rounds, save_file=save_file, frequency=frequency, channel=channel, networks=networks, load=load, nf=nf, max_signal=max_signal, min_signal=min_signal, srp_networks=srp_networks, srp_load=srp_load, **kwargs)
