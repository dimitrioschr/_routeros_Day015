"""RouterOS CLI command ``/routing/isis/instance/disable``.

Built-in ``disable`` verb for menu ``/routing/isis/instance``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/isis/instance/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, vrf: _Any = None, afi: _Any = None, system_id: _Any = None, areas: _Any = None, areas_max: _Any = None, in_filter_chain: _Any = None, metric_type: _Any = None, l1_redistribute: _Any = None, l1_out_filter_select: _Any = None, l1_out_filter_chain: _Any = None, l1_originate_default: _Any = None, l1_lsp_max_size: _Any = None, l1_lsp_max_age: _Any = None, l1_lsp_update_interval: _Any = None, l1_lsp_refresh_interval: _Any = None, l2_redistribute: _Any = None, l2_out_filter_select: _Any = None, l2_out_filter_chain: _Any = None, l2_originate_default: _Any = None, l2_lsp_max_size: _Any = None, l2_lsp_max_age: _Any = None, l2_lsp_update_interval: _Any = None, l2_lsp_refresh_interval: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/isis/instance/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, vrf=vrf, afi=afi, system_id=system_id, areas=areas, areas_max=areas_max, in_filter_chain=in_filter_chain, metric_type=metric_type, l1_redistribute=l1_redistribute, l1_out_filter_select=l1_out_filter_select, l1_out_filter_chain=l1_out_filter_chain, l1_originate_default=l1_originate_default, l1_lsp_max_size=l1_lsp_max_size, l1_lsp_max_age=l1_lsp_max_age, l1_lsp_update_interval=l1_lsp_update_interval, l1_lsp_refresh_interval=l1_lsp_refresh_interval, l2_redistribute=l2_redistribute, l2_out_filter_select=l2_out_filter_select, l2_out_filter_chain=l2_out_filter_chain, l2_originate_default=l2_originate_default, l2_lsp_max_size=l2_lsp_max_size, l2_lsp_max_age=l2_lsp_max_age, l2_lsp_update_interval=l2_lsp_update_interval, l2_lsp_refresh_interval=l2_lsp_refresh_interval, **kwargs)
