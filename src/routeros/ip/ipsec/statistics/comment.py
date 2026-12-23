"""RouterOS CLI command ``/ip/ipsec/statistics/comment``.

Built-in ``comment`` verb for menu ``/ip/ipsec/statistics``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/statistics/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, in_errors: _Any = None, in_buffer_errors: _Any = None, in_header_errors: _Any = None, in_no_states: _Any = None, in_state_protocol_errors: _Any = None, in_state_mode_errors: _Any = None, in_state_sequence_errors: _Any = None, in_state_expired: _Any = None, in_state_mismatches: _Any = None, in_state_invalid: _Any = None, in_template_mismatches: _Any = None, in_no_policies: _Any = None, in_policy_blocked: _Any = None, in_policy_errors: _Any = None, out_errors: _Any = None, out_bundle_errors: _Any = None, out_bundle_check_errors: _Any = None, out_no_states: _Any = None, out_state_protocol_errors: _Any = None, out_state_mode_errors: _Any = None, out_state_sequence_errors: _Any = None, out_state_expired: _Any = None, out_policy_blocked: _Any = None, out_policy_dead: _Any = None, out_policy_errors: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/statistics/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, in_errors=in_errors, in_buffer_errors=in_buffer_errors, in_header_errors=in_header_errors, in_no_states=in_no_states, in_state_protocol_errors=in_state_protocol_errors, in_state_mode_errors=in_state_mode_errors, in_state_sequence_errors=in_state_sequence_errors, in_state_expired=in_state_expired, in_state_mismatches=in_state_mismatches, in_state_invalid=in_state_invalid, in_template_mismatches=in_template_mismatches, in_no_policies=in_no_policies, in_policy_blocked=in_policy_blocked, in_policy_errors=in_policy_errors, out_errors=out_errors, out_bundle_errors=out_bundle_errors, out_bundle_check_errors=out_bundle_check_errors, out_no_states=out_no_states, out_state_protocol_errors=out_state_protocol_errors, out_state_mode_errors=out_state_mode_errors, out_state_sequence_errors=out_state_sequence_errors, out_state_expired=out_state_expired, out_policy_blocked=out_policy_blocked, out_policy_dead=out_policy_dead, out_policy_errors=out_policy_errors, **kwargs)
