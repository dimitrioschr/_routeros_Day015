"""RouterOS CLI command ``/routing/stats/process/disable``.

Built-in ``disable`` verb for menu ``/routing/stats/process``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/stats/process/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, tasks: _Any = None, private_mem_blocks: _Any = None, shared_mem_blocks: _Any = None, pss: _Any = None, rss: _Any = None, vms: _Any = None, retired: _Any = None, id: _Any = None, pid: _Any = None, rpid: _Any = None, task_count: _Any = None, process_time: _Any = None, kernel_time: _Any = None, in_rpc_queue: _Any = None, out_rpc_queue: _Any = None, cur_busy: _Any = None, max_busy: _Any = None, cur_calc: _Any = None, max_calc: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/stats/process/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, tasks=tasks, private_mem_blocks=private_mem_blocks, shared_mem_blocks=shared_mem_blocks, pss=pss, rss=rss, vms=vms, retired=retired, id=id, pid=pid, rpid=rpid, task_count=task_count, process_time=process_time, kernel_time=kernel_time, in_rpc_queue=in_rpc_queue, out_rpc_queue=out_rpc_queue, cur_busy=cur_busy, max_busy=max_busy, cur_calc=cur_calc, max_calc=max_calc, **kwargs)
