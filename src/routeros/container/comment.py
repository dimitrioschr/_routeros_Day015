"""RouterOS CLI command ``/container/comment``.

Built-in ``comment`` verb for menu ``/container``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'container/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, file: _Any = None, remote_image: _Any = None, ignore_remote_image_change: _Any = None, check_certificate: _Any = None, name: _Any = None, privileged: _Any = None, interface: _Any = None, env: _Any = None, envlists: _Any = None, labels: _Any = None, entrypoint: _Any = None, cmd: _Any = None, shell: _Any = None, stop_signal: _Any = None, stop_time: _Any = None, root_dir: _Any = None, layer_dir: _Any = None, mount: _Any = None, tmpfs: _Any = None, mountlists: _Any = None, shm_size: _Any = None, dns: _Any = None, default_dns: _Any = None, hostname: _Any = None, domain_name: _Any = None, workdir: _Any = None, logging: _Any = None, start_on_boot: _Any = None, stop_on_unhealthy: _Any = None, restart_policy: _Any = None, restart_max_count: _Any = None, restart_interval: _Any = None, user: _Any = None, cpu_list: _Any = None, memory_high: _Any = None, memory_max: _Any = None, swap_max: _Any = None, devices: _Any = None, hosts: _Any = None, healthcheck_cmd: _Any = None, healthcheck_interval: _Any = None, healthcheck_timeout: _Any = None, healthcheck_start_period: _Any = None, healthcheck_start_interval: _Any = None, healthcheck_retries: _Any = None, healthcheck_status: _Any = None, tag: _Any = None, os: _Any = None, arch: _Any = None, env_current: _Any = None, image_labels: _Any = None, default_entrypoint: _Any = None, default_cmd: _Any = None, default_shell: _Any = None, default_stop_signal: _Any = None, default_workdir: _Any = None, restart_count: _Any = None, default_user: _Any = None, memory_current: _Any = None, swap_current: _Any = None, cpu_usage: _Any = None, container_size: _Any = None, data_size: _Any = None, image_id: _Any = None, config_json: _Any = None, layers: _Any = None, default_healthcheck_cmd: _Any = None, default_healthcheck_interval: _Any = None, default_healthcheck_timeout: _Any = None, default_healthcheck_start_period: _Any = None, default_healthcheck_start_interval: _Any = None, default_healthcheck_retries: _Any = None, check_update_result: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/container/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file=file, remote_image=remote_image, ignore_remote_image_change=ignore_remote_image_change, check_certificate=check_certificate, name=name, privileged=privileged, interface=interface, env=env, envlists=envlists, labels=labels, entrypoint=entrypoint, cmd=cmd, shell=shell, stop_signal=stop_signal, stop_time=stop_time, root_dir=root_dir, layer_dir=layer_dir, mount=mount, tmpfs=tmpfs, mountlists=mountlists, shm_size=shm_size, dns=dns, default_dns=default_dns, hostname=hostname, domain_name=domain_name, workdir=workdir, logging=logging, start_on_boot=start_on_boot, stop_on_unhealthy=stop_on_unhealthy, restart_policy=restart_policy, restart_max_count=restart_max_count, restart_interval=restart_interval, user=user, cpu_list=cpu_list, memory_high=memory_high, memory_max=memory_max, swap_max=swap_max, devices=devices, hosts=hosts, healthcheck_cmd=healthcheck_cmd, healthcheck_interval=healthcheck_interval, healthcheck_timeout=healthcheck_timeout, healthcheck_start_period=healthcheck_start_period, healthcheck_start_interval=healthcheck_start_interval, healthcheck_retries=healthcheck_retries, healthcheck_status=healthcheck_status, tag=tag, os=os, arch=arch, env_current=env_current, image_labels=image_labels, default_entrypoint=default_entrypoint, default_cmd=default_cmd, default_shell=default_shell, default_stop_signal=default_stop_signal, default_workdir=default_workdir, restart_count=restart_count, default_user=default_user, memory_current=memory_current, swap_current=swap_current, cpu_usage=cpu_usage, container_size=container_size, data_size=data_size, image_id=image_id, config_json=config_json, layers=layers, default_healthcheck_cmd=default_healthcheck_cmd, default_healthcheck_interval=default_healthcheck_interval, default_healthcheck_timeout=default_healthcheck_timeout, default_healthcheck_start_period=default_healthcheck_start_period, default_healthcheck_start_interval=default_healthcheck_start_interval, default_healthcheck_retries=default_healthcheck_retries, check_update_result=check_update_result, **kwargs)
