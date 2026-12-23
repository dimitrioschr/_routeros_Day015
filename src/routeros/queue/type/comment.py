"""RouterOS CLI command ``/queue/type/comment``.

Built-in ``comment`` verb for menu ``/queue/type``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'queue/type/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, kind: _Any = None, bfifo_limit: _Any = None, pfifo_limit: _Any = None, red_limit: _Any = None, red_min_threshold: _Any = None, red_max_threshold: _Any = None, red_burst: _Any = None, red_avg_packet: _Any = None, sfq_perturb: _Any = None, sfq_allot: _Any = None, pcq_rate: _Any = None, pcq_limit: _Any = None, pcq_classifier: _Any = None, pcq_total_limit: _Any = None, pcq_burst_rate: _Any = None, pcq_burst_threshold: _Any = None, pcq_burst_time: _Any = None, pcq_src_address_mask: _Any = None, pcq_dst_address_mask: _Any = None, pcq_src_address6_mask: _Any = None, pcq_dst_address6_mask: _Any = None, mq_pfifo_limit: _Any = None, codel_limit: _Any = None, codel_interval: _Any = None, codel_target: _Any = None, codel_ecn: _Any = None, codel_ce_threshold: _Any = None, fq_codel_limit: _Any = None, fq_codel_interval: _Any = None, fq_codel_target: _Any = None, fq_codel_ecn: _Any = None, fq_codel_ce_threshold: _Any = None, fq_codel_flows: _Any = None, fq_codel_memlimit: _Any = None, fq_codel_quantum: _Any = None, cake_bandwidth: _Any = None, cake_autorate_ingress: _Any = None, cake_overhead: _Any = None, cake_mpu: _Any = None, cake_atm: _Any = None, cake_overhead_scheme: _Any = None, cake_rtt: _Any = None, cake_rtt_scheme: _Any = None, cake_diffserv: _Any = None, cake_flowmode: _Any = None, cake_nat: _Any = None, cake_wash: _Any = None, cake_ack_filter: _Any = None, cake_memlimit: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/queue/type/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, kind=kind, bfifo_limit=bfifo_limit, pfifo_limit=pfifo_limit, red_limit=red_limit, red_min_threshold=red_min_threshold, red_max_threshold=red_max_threshold, red_burst=red_burst, red_avg_packet=red_avg_packet, sfq_perturb=sfq_perturb, sfq_allot=sfq_allot, pcq_rate=pcq_rate, pcq_limit=pcq_limit, pcq_classifier=pcq_classifier, pcq_total_limit=pcq_total_limit, pcq_burst_rate=pcq_burst_rate, pcq_burst_threshold=pcq_burst_threshold, pcq_burst_time=pcq_burst_time, pcq_src_address_mask=pcq_src_address_mask, pcq_dst_address_mask=pcq_dst_address_mask, pcq_src_address6_mask=pcq_src_address6_mask, pcq_dst_address6_mask=pcq_dst_address6_mask, mq_pfifo_limit=mq_pfifo_limit, codel_limit=codel_limit, codel_interval=codel_interval, codel_target=codel_target, codel_ecn=codel_ecn, codel_ce_threshold=codel_ce_threshold, fq_codel_limit=fq_codel_limit, fq_codel_interval=fq_codel_interval, fq_codel_target=fq_codel_target, fq_codel_ecn=fq_codel_ecn, fq_codel_ce_threshold=fq_codel_ce_threshold, fq_codel_flows=fq_codel_flows, fq_codel_memlimit=fq_codel_memlimit, fq_codel_quantum=fq_codel_quantum, cake_bandwidth=cake_bandwidth, cake_autorate_ingress=cake_autorate_ingress, cake_overhead=cake_overhead, cake_mpu=cake_mpu, cake_atm=cake_atm, cake_overhead_scheme=cake_overhead_scheme, cake_rtt=cake_rtt, cake_rtt_scheme=cake_rtt_scheme, cake_diffserv=cake_diffserv, cake_flowmode=cake_flowmode, cake_nat=cake_nat, cake_wash=cake_wash, cake_ack_filter=cake_ack_filter, cake_memlimit=cake_memlimit, **kwargs)
