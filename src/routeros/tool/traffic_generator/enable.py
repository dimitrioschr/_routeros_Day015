"""RouterOS CLI command ``/tool/traffic-generator/enable``.

Built-in ``enable`` verb for menu ``/tool/traffic-generator``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/traffic-generator/enable'
__all__ = ['enable']


@_command(__routeros_path__)
def enable(*args: _Any, test_id: _Any = None, measure_out_of_order: _Any = None, latency_distribution_max: _Any = None, stats_samples_to_keep: _Any = None, running: _Any = None, latency_distribution_samples: _Any = None, latency_distribution_measure_interval: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/traffic-generator/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, test_id=test_id, measure_out_of_order=measure_out_of_order, latency_distribution_max=latency_distribution_max, stats_samples_to_keep=stats_samples_to_keep, running=running, latency_distribution_samples=latency_distribution_samples, latency_distribution_measure_interval=latency_distribution_measure_interval, **kwargs)
