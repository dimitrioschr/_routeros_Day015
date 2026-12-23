"""RouterOS CLI command ``/disk/btrfs/subvolume/comment``.

Built-in ``comment`` verb for menu ``/disk/btrfs/subvolume``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/btrfs/subvolume/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, fs: _Any = None, parent: _Any = None, name: _Any = None, read_only: _Any = None, mount: _Any = None, mountpoint: _Any = None, top_level: _Any = None, fullname: _Any = None, uuid: _Any = None, received_uuid: _Any = None, creation_time: _Any = None, subvolume_id: _Any = None, generation: _Any = None, dead: _Any = None, snapshot: _Any = None, send_trans_id: _Any = None, send_time: _Any = None, recv_trans_id: _Any = None, recv_time: _Any = None, snapshots: _Any = None, path: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/btrfs/subvolume/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, fs=fs, parent=parent, name=name, read_only=read_only, mount=mount, mountpoint=mountpoint, top_level=top_level, fullname=fullname, uuid=uuid, received_uuid=received_uuid, creation_time=creation_time, subvolume_id=subvolume_id, generation=generation, dead=dead, snapshot=snapshot, send_trans_id=send_trans_id, send_time=send_time, recv_trans_id=recv_trans_id, recv_time=recv_time, snapshots=snapshots, path=path, **kwargs)
