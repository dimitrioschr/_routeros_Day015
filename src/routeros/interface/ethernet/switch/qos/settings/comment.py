"""RouterOS CLI command ``/interface/ethernet/switch/qos/settings/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/switch/qos/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/qos/settings/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, multicast_buffers: _Any = None, mirror_buffers: _Any = None, mirror_profile: _Any = None, shared_buffers: _Any = None, lossless_buffers: _Any = None, lossless_traffic_class: _Any = None, cut_through: _Any = None, cut_through_pcp: _Any = None, wred_threshold: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/qos/settings/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, multicast_buffers=multicast_buffers, mirror_buffers=mirror_buffers, mirror_profile=mirror_profile, shared_buffers=shared_buffers, lossless_buffers=lossless_buffers, lossless_traffic_class=lossless_traffic_class, cut_through=cut_through, cut_through_pcp=cut_through_pcp, wred_threshold=wred_threshold, **kwargs)
