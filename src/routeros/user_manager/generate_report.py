"""RouterOS CLI command ``/user-manager/generate-report``.

Writes the sessions to a file in um5files/PRIVATE/GENERATED/reports, from a template.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/generate-report'
__all__ = ['generate_report']


@_command(__routeros_path__)
def generate_report(*args: _Any, columns: _Any = None, report_template: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/generate-report``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, columns=columns, report_template=report_template, **kwargs)
