"""RouterOS CLI command ``/system/resource/comment``.

Built-in ``comment`` verb for menu ``/system/resource``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/resource/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, uptime: _Any = None, version: _Any = None, build_time: _Any = None, minimum_version: _Any = None, free_memory: _Any = None, total_memory: _Any = None, cpu: _Any = None, cpu_count: _Any = None, cpu_frequency: _Any = None, cpu_load: _Any = None, free_hdd_space: _Any = None, total_hdd_space: _Any = None, write_sect_since_reboot: _Any = None, write_sect_total: _Any = None, bad_blocks: _Any = None, architecture_name: _Any = None, board_name: _Any = None, platform: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/resource/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, uptime=uptime, version=version, build_time=build_time, minimum_version=minimum_version, free_memory=free_memory, total_memory=total_memory, cpu=cpu, cpu_count=cpu_count, cpu_frequency=cpu_frequency, cpu_load=cpu_load, free_hdd_space=free_hdd_space, total_hdd_space=total_hdd_space, write_sect_since_reboot=write_sect_since_reboot, write_sect_total=write_sect_total, bad_blocks=bad_blocks, architecture_name=architecture_name, board_name=board_name, platform=platform, **kwargs)
