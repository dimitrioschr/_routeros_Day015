"""RouterOS CLI command ``/certificate/issued-revoke``.

Revoke a certificate issued by an authority on this router. The certificate is added to the revocation list of the authority.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/issued-revoke'
__all__ = ['issued_revoke']


@_command(__routeros_path__)
def issued_revoke(*args: _Any, active: _Any = None, inactive: _Any = None, name: _Any = None, pem: _Any = None, trust_store: _Any = None, digest_algorithm: _Any = None, trusted: _Any = None, common_name: _Any = None, organization: _Any = None, unit: _Any = None, locality: _Any = None, state: _Any = None, country: _Any = None, subject_alt_name: _Any = None, key_size: _Any = None, key_usage: _Any = None, days_valid: _Any = None, ca_crl_host: _Any = None, ca: _Any = None, scep_url: _Any = None, fingerprint: _Any = None, req_fingerprint: _Any = None, ca_fingerprint: _Any = None, expires_after: _Any = None, challenge_password: _Any = None, domain_names: _Any = None, directory_url: _Any = None, acme_status: _Any = None, revoked: _Any = None, status: _Any = None, issuer: _Any = None, key_type: _Any = None, invalid_before: _Any = None, invalid_after: _Any = None, serial_number: _Any = None, akid: _Any = None, skid: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/issued-revoke``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, active=active, inactive=inactive, name=name, pem=pem, trust_store=trust_store, digest_algorithm=digest_algorithm, trusted=trusted, common_name=common_name, organization=organization, unit=unit, locality=locality, state=state, country=country, subject_alt_name=subject_alt_name, key_size=key_size, key_usage=key_usage, days_valid=days_valid, ca_crl_host=ca_crl_host, ca=ca, scep_url=scep_url, fingerprint=fingerprint, req_fingerprint=req_fingerprint, ca_fingerprint=ca_fingerprint, expires_after=expires_after, challenge_password=challenge_password, domain_names=domain_names, directory_url=directory_url, acme_status=acme_status, revoked=revoked, status=status, issuer=issuer, key_type=key_type, invalid_before=invalid_before, invalid_after=invalid_after, serial_number=serial_number, akid=akid, skid=skid, **kwargs)
