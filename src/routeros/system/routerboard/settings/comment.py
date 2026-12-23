"""RouterOS CLI command ``/system/routerboard/settings/comment``.

Built-in ``comment`` verb for menu ``/system/routerboard/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/routerboard/settings/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, auto_upgrade: _Any = None, baud_rate: _Any = None, boot_delay: _Any = None, init_delay: _Any = None, enter_setup_on: _Any = None, boot_device: _Any = None, preboot_etherboot: _Any = None, preboot_etherboot_server: _Any = None, etherboot_port: _Any = None, boot_os: _Any = None, regulatory_domain_ce: _Any = None, cpu_mode: _Any = None, cpu_frequency: _Any = None, memory_frequency: _Any = None, memory_data_rate: _Any = None, preferred_architecture: _Any = None, boot_protocol: _Any = None, enable_jumper_reset: _Any = None, force_backup_booter: _Any = None, silent_boot: _Any = None, disable_pci: _Any = None, gpio_function: _Any = None, protected_routerboot: _Any = None, reformat_hold_button: _Any = None, reformat_hold_button_max: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/routerboard/settings/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, auto_upgrade=auto_upgrade, baud_rate=baud_rate, boot_delay=boot_delay, init_delay=init_delay, enter_setup_on=enter_setup_on, boot_device=boot_device, preboot_etherboot=preboot_etherboot, preboot_etherboot_server=preboot_etherboot_server, etherboot_port=etherboot_port, boot_os=boot_os, regulatory_domain_ce=regulatory_domain_ce, cpu_mode=cpu_mode, cpu_frequency=cpu_frequency, memory_frequency=memory_frequency, memory_data_rate=memory_data_rate, preferred_architecture=preferred_architecture, boot_protocol=boot_protocol, enable_jumper_reset=enable_jumper_reset, force_backup_booter=force_backup_booter, silent_boot=silent_boot, disable_pci=disable_pci, gpio_function=gpio_function, protected_routerboot=protected_routerboot, reformat_hold_button=reformat_hold_button, reformat_hold_button_max=reformat_hold_button_max, **kwargs)
