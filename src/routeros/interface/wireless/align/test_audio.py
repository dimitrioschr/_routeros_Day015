"""RouterOS CLI command ``/interface/wireless/align/test-audio``.

RouterOS command reference for /interface/wireless/align/test-audio.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/align/test-audio'
__all__ = ['test_audio']


def test_audio(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/align/test-audio``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
