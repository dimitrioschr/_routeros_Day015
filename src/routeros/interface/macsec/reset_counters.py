"""RouterOS CLI command ``/interface/macsec/reset-counters``.

Reset all detailed MACsec SecY, Secure Channel (SC), and Secure Association (SA) counters to zero for the selected interface. See MACsec for counter interpretation and troubleshooting.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/macsec/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, name: _Any = None, mtu: _Any = None, interface: _Any = None, cak: _Any = None, ckn: _Any = None, profile: _Any = None, status: _Any = None, tx_untagged: _Any = None, rx_untagged: _Any = None, tx_too_long: _Any = None, rx_no_tag: _Any = None, rx_bad_tag: _Any = None, rx_unknown_sci: _Any = None, rx_no_sci: _Any = None, rx_overrun: _Any = None, tx_sc_protected_byte: _Any = None, tx_sc_protected_packet: _Any = None, tx_sc_encrypted_byte: _Any = None, tx_sc_encrypted_packet: _Any = None, rx_sc_validated_byte: _Any = None, rx_sc_decrypted_byte: _Any = None, rx_sc_unchecked: _Any = None, rx_sc_delayed: _Any = None, rx_sc_ok: _Any = None, rx_sc_invalid: _Any = None, rx_sc_late: _Any = None, rx_sc_not_valid: _Any = None, rx_sc_not_using_sa: _Any = None, rx_sc_unused_sa: _Any = None, rx_sa_ok: _Any = None, rx_sa_invalid: _Any = None, rx_sa_not_valid: _Any = None, rx_sa_not_using_sa: _Any = None, rx_sa_unused_sa: _Any = None, tx_sa_protected: _Any = None, tx_sa_encrypted: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/macsec/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, interface=interface, cak=cak, ckn=ckn, profile=profile, status=status, tx_untagged=tx_untagged, rx_untagged=rx_untagged, tx_too_long=tx_too_long, rx_no_tag=rx_no_tag, rx_bad_tag=rx_bad_tag, rx_unknown_sci=rx_unknown_sci, rx_no_sci=rx_no_sci, rx_overrun=rx_overrun, tx_sc_protected_byte=tx_sc_protected_byte, tx_sc_protected_packet=tx_sc_protected_packet, tx_sc_encrypted_byte=tx_sc_encrypted_byte, tx_sc_encrypted_packet=tx_sc_encrypted_packet, rx_sc_validated_byte=rx_sc_validated_byte, rx_sc_decrypted_byte=rx_sc_decrypted_byte, rx_sc_unchecked=rx_sc_unchecked, rx_sc_delayed=rx_sc_delayed, rx_sc_ok=rx_sc_ok, rx_sc_invalid=rx_sc_invalid, rx_sc_late=rx_sc_late, rx_sc_not_valid=rx_sc_not_valid, rx_sc_not_using_sa=rx_sc_not_using_sa, rx_sc_unused_sa=rx_sc_unused_sa, rx_sa_ok=rx_sa_ok, rx_sa_invalid=rx_sa_invalid, rx_sa_not_valid=rx_sa_not_valid, rx_sa_not_using_sa=rx_sa_not_using_sa, rx_sa_unused_sa=rx_sa_unused_sa, tx_sa_protected=tx_sa_protected, tx_sa_encrypted=tx_sa_encrypted, **kwargs)
