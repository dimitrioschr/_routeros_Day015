"""RouterOS CLI command ``/tool/fetch``.

Download and upload files and make HTTP requests from the console or scripts. See the Fetch guide.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/fetch'
__all__ = ['fetch']


@_command(__routeros_path__)
def fetch(*args: _Any, url: _Any = None, output: _Any = None, http_method: _Any = None, http_auth_scheme: _Any = None, http_data: _Any = None, http_header_field: _Any = None, check_certificate: _Any = None, certificate: _Any = None, tls_version: _Any = None, address: _Any = None, src_address: _Any = None, port: _Any = None, mode: _Any = None, http_content_encoding: _Any = None, ip_type: _Any = None, src_path: _Any = None, dst_path: _Any = None, user: _Any = None, password: _Any = None, host: _Any = None, ascii: _Any = None, upload: _Any = None, sftp_known_hosts_ignore: _Any = None, keep_result: _Any = None, idle_timeout: _Any = None, http_max_redirect_count: _Any = None, http_percent_encoding: _Any = None, http_version: _Any = None, status: _Any = None, code: _Any = None, downloaded: _Any = None, uploaded: _Any = None, total: _Any = None, duration: _Any = None, data: _Any = None, http_headers: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/fetch``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, url=url, output=output, http_method=http_method, http_auth_scheme=http_auth_scheme, http_data=http_data, http_header_field=http_header_field, check_certificate=check_certificate, certificate=certificate, tls_version=tls_version, address=address, src_address=src_address, port=port, mode=mode, http_content_encoding=http_content_encoding, ip_type=ip_type, src_path=src_path, dst_path=dst_path, user=user, password=password, host=host, ascii=ascii, upload=upload, sftp_known_hosts_ignore=sftp_known_hosts_ignore, keep_result=keep_result, idle_timeout=idle_timeout, http_max_redirect_count=http_max_redirect_count, http_percent_encoding=http_percent_encoding, http_version=http_version, status=status, code=code, downloaded=downloaded, uploaded=uploaded, total=total, duration=duration, data=data, http_headers=http_headers, **kwargs)
