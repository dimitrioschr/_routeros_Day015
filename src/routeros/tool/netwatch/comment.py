"""RouterOS CLI command ``/tool/netwatch/comment``.

Built-in ``comment`` verb for menu ``/tool/netwatch``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/netwatch/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, host: _Any = None, type: _Any = None, src_address: _Any = None, interval: _Any = None, timeout: _Any = None, start_delay: _Any = None, startup_delay: _Any = None, ignore_initial_up: _Any = None, ignore_initial_down: _Any = None, thr_fail_count: _Any = None, up_script: _Any = None, down_script: _Any = None, test_script: _Any = None, packet_interval: _Any = None, packet_count: _Any = None, packet_size: _Any = None, ttl: _Any = None, accept_icmp_time_exceeded: _Any = None, early_success_detection: _Any = None, early_failure_detection: _Any = None, thr_max: _Any = None, thr_avg: _Any = None, thr_stdev: _Any = None, thr_jitter: _Any = None, thr_loss_percent: _Any = None, thr_loss_count: _Any = None, port: _Any = None, thr_tcp_conn_time: _Any = None, thr_http_time: _Any = None, http_host: _Any = None, http_path: _Any = None, http_codes: _Any = None, certificate: _Any = None, check_certificate: _Any = None, sni: _Any = None, record_type: _Any = None, dns_server: _Any = None, thr_resolve_time: _Any = None, status: _Any = None, since: _Any = None, done_tests: _Any = None, failed_tests: _Any = None, sent_count: _Any = None, response_count: _Any = None, loss_count: _Any = None, loss_percent: _Any = None, rtt_avg: _Any = None, rtt_min: _Any = None, rtt_max: _Any = None, rtt_jitter: _Any = None, rtt_stdev: _Any = None, tcp_connect_time: _Any = None, http_status_code: _Any = None, http_resp_time: _Any = None, ip: _Any = None, ip6: _Any = None, name_servers: _Any = None, mail_servers: _Any = None, resolve_time: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/netwatch/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, host=host, type=type, src_address=src_address, interval=interval, timeout=timeout, start_delay=start_delay, startup_delay=startup_delay, ignore_initial_up=ignore_initial_up, ignore_initial_down=ignore_initial_down, thr_fail_count=thr_fail_count, up_script=up_script, down_script=down_script, test_script=test_script, packet_interval=packet_interval, packet_count=packet_count, packet_size=packet_size, ttl=ttl, accept_icmp_time_exceeded=accept_icmp_time_exceeded, early_success_detection=early_success_detection, early_failure_detection=early_failure_detection, thr_max=thr_max, thr_avg=thr_avg, thr_stdev=thr_stdev, thr_jitter=thr_jitter, thr_loss_percent=thr_loss_percent, thr_loss_count=thr_loss_count, port=port, thr_tcp_conn_time=thr_tcp_conn_time, thr_http_time=thr_http_time, http_host=http_host, http_path=http_path, http_codes=http_codes, certificate=certificate, check_certificate=check_certificate, sni=sni, record_type=record_type, dns_server=dns_server, thr_resolve_time=thr_resolve_time, status=status, since=since, done_tests=done_tests, failed_tests=failed_tests, sent_count=sent_count, response_count=response_count, loss_count=loss_count, loss_percent=loss_percent, rtt_avg=rtt_avg, rtt_min=rtt_min, rtt_max=rtt_max, rtt_jitter=rtt_jitter, rtt_stdev=rtt_stdev, tcp_connect_time=tcp_connect_time, http_status_code=http_status_code, http_resp_time=http_resp_time, ip=ip, ip6=ip6, name_servers=name_servers, mail_servers=mail_servers, resolve_time=resolve_time, **kwargs)
