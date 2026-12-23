"""RouterOS CLI command ``/routing/filter/select-rule/disable``.

Built-in ``disable`` verb for menu ``/routing/filter/select-rule``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/filter/select-rule/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, chain: _Any = None, do_where: _Any = None, do_group_num: _Any = None, do_group_prfx: _Any = None, do_select_num: _Any = None, do_select_prfx: _Any = None, do_take: _Any = None, do_jump: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/filter/select-rule/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, chain=chain, do_where=do_where, do_group_num=do_group_num, do_group_prfx=do_group_prfx, do_select_num=do_select_num, do_select_prfx=do_select_prfx, do_take=do_take, do_jump=do_jump, **kwargs)
