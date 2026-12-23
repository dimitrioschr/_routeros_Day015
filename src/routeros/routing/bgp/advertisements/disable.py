"""RouterOS CLI command ``/routing/bgp/advertisements/disable``.

Built-in ``disable`` verb for menu ``/routing/bgp/advertisements``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bgp/advertisements/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, peer: _Any = None, dst: _Any = None, afi: _Any = None, local_pref: _Any = None, med: _Any = None, nexthop: _Any = None, nlri: _Any = None, withdrawn: _Any = None, origin: _Any = None, as_path: _Any = None, as4_path: _Any = None, communities: _Any = None, ext_communities: _Any = None, large_communities: _Any = None, atomic_aggregate: _Any = None, aggregator: _Any = None, as4_aggregator: _Any = None, originator_id: _Any = None, cluster_list: _Any = None, igp_metric: _Any = None, otc: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bgp/advertisements/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, peer=peer, dst=dst, afi=afi, local_pref=local_pref, med=med, nexthop=nexthop, nlri=nlri, withdrawn=withdrawn, origin=origin, as_path=as_path, as4_path=as4_path, communities=communities, ext_communities=ext_communities, large_communities=large_communities, atomic_aggregate=atomic_aggregate, aggregator=aggregator, as4_aggregator=as4_aggregator, originator_id=originator_id, cluster_list=cluster_list, igp_metric=igp_metric, otc=otc, **kwargs)
