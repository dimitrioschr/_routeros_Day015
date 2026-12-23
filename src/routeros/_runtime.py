"""Shared runtime for the generated RouterOS CLI package.

Every generated command function calls :func:`invoke`.  By default ``invoke``
returns a :class:`Command` object describing the RouterOS CLI invocation, so the
whole tree can be explored and tested without a live router::

    import routeros
    cmd = routeros.ip.address.add(address="192.168.88.2/24", interface="ether1")
    cmd.to_cli()  # "/ip/address add address=192.168.88.2/24 interface=ether1"

Python-friendly keyword names are mapped back to RouterOS names using the
generated argument schema, for example ``src_address`` becomes ``src-address``
and ``do_not_fragment=True`` becomes the bare switch ``do-not-fragment``.
Arguments left as ``None`` are omitted from the rendered command entirely.

Generated commands expose ``bind`` to create reusable closures with preset
keyword arguments::

    ping_google = routeros.tool.ping.bind(address="8.8.8.8")
    ping_google(count=4)  # /tool/ping address=8.8.8.8 count=4

To execute commands, register an executor callback that receives the CLI
string and returns whatever your transport produces::

    import routeros
    routeros.set_executor(my_ssh_sender)
    routeros.ip.address.print()

When an executor is registered, generated functions execute immediately and
return the executor's result instead of a :class:`Command`.
"""

from __future__ import annotations

import inspect
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from functools import partial, wraps
from typing import Any

Executor = Callable[[str], Any]

_executor: Executor | None = None


def set_executor(executor: Executor | None) -> None:
    """Register (or clear with ``None``) the global RouterOS CLI executor."""
    global _executor
    _executor = executor


def get_executor() -> Executor | None:
    """Return the currently registered executor, if any."""
    return _executor


def clear_executor() -> None:
    """Remove the global executor, returning to command-object mode."""
    set_executor(None)


def _format_value(value: Any) -> str:
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, (list, tuple)):
        return ",".join(_format_value(item) for item in value)
    if value is None:
        return ""
    text = str(value)
    if not text:
        return '""'
    if any(ch.isspace() for ch in text) or any(ch in text for ch in '"\\'):
        escaped = text.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return text


@dataclass(frozen=True)
class Command:
    """A RouterOS CLI invocation."""

    path: str
    args: tuple[Any, ...] = ()
    kwargs: Mapping[str, Any] = field(default_factory=dict)

    @property
    def routeros_path(self) -> str:
        """Return the console path, e.g. ``/ip/address/add``."""
        return "/" + self.path.strip("/")

    def to_cli(self) -> str:
        """Render the invocation as a RouterOS console command line."""
        parts = [self.routeros_path]
        for value in self.args:
            formatted = _format_value(value)
            if formatted:
                parts.append(formatted)
        for key, value in self.kwargs.items():
            if value is None:
                continue
            if value is True:
                parts.append(str(key))
            elif value is False:
                parts.append(f"!{key}")
            else:
                parts.append(f"{key}={_format_value(value)}")
        return " ".join(parts)

    def run(self, executor: Executor | None = None) -> Any:
        """Execute the command with ``executor`` or the global executor."""
        execute = executor if executor is not None else _executor
        if execute is None:
            raise RuntimeError(
                "No RouterOS executor is configured. Call routeros.set_executor(...) "
                "or pass executor=... to Command.run()."
            )
        return execute(self.to_cli())

    def __str__(self) -> str:  # pragma: no cover - trivial
        return self.to_cli()


def _schema_lookup(full_path: str) -> tuple[dict[str, str], dict[str, str]]:
    """Return ``(arg_map, type_map)`` for a RouterOS console path."""
    try:
        from routeros import _schema
    except ImportError:  # pragma: no cover - schema is generated alongside
        return {}, {}

    mapping = _schema.COMMAND_ARGS.get(full_path)
    types = _schema.COMMAND_TYPES.get(full_path)
    if mapping is not None:
        return mapping, types or {}

    # Built-in verbs such as /ip/address/print take the parent menu's arguments.
    parent = full_path.rsplit("/", 1)[0]
    mapping = _schema.MENU_ARGS.get(parent)
    types = _schema.MENU_TYPES.get(parent)
    if mapping is not None:
        return mapping, types or {}
    return {}, {}


def resolve(full_path: str, kwargs: Mapping[str, Any]) -> dict[str, Any]:
    """Map Python keyword names to RouterOS parameter names for ``full_path``.

    Values that are ``None`` are dropped so omitted arguments never appear in
    the rendered command. Unknown names are passed through with underscores
    converted to dashes, so arbitrary RouterOS parameters remain usable even
    when absent from the schema.
    """
    mapping, _types = _schema_lookup(full_path.strip("/"))
    resolved: dict[str, Any] = {}
    for name, value in kwargs.items():
        if value is None:
            continue
        routeros_name = mapping.get(name)
        if routeros_name is None:
            routeros_name = name.replace("_", "-")
        resolved[routeros_name] = value
    return resolved


def invoke(full_path: str, *args: Any, **kwargs: Any) -> Any:
    """Build a :class:`Command`, or execute it when an executor is registered."""
    clean_path = full_path.strip("/")
    mapped = resolve(clean_path, kwargs)
    command = Command(clean_path, args=args, kwargs=mapped)
    execute = _executor
    if execute is not None:
        return execute(command.to_cli())
    return command


def bind(func: Callable[..., Any], **preset: Any) -> Callable[..., Any]:
    """Return a closure that invokes ``func`` with preset keyword arguments.

    Preset values that are ``None`` are ignored. Bound values are merged into
    every call and may be overridden by passing the same keyword again. The
    closure's signature hides the keyword-only parameters that were bound, so
    introspection shows only the remaining arguments. The returned callable
    also exposes ``bind`` for chaining more presets.
    """
    bound_values = {name: value for name, value in preset.items() if value is not None}

    @wraps(func)
    def bound(*args: Any, **kwargs: Any) -> Any:
        merged = dict(bound_values)
        merged.update(kwargs)
        return func(*args, **merged)

    try:
        signature = inspect.signature(func)
    except (TypeError, ValueError):
        pass
    else:
        parameters = [
            parameter
            for name, parameter in signature.parameters.items()
            if not (
                name in bound_values
                and parameter.kind is inspect.Parameter.KEYWORD_ONLY
            )
        ]
        bound.__signature__ = signature.replace(parameters=parameters)

    bound.__routeros_preset__ = dict(bound_values)
    bound.bind = partial(bind, bound)
    return bound


def command(
    path: str | None = None,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator that marks a generated command function.

    The function keeps its original signature and gets ``__routeros_path__``
    metadata plus a ``bind`` helper bound to the function itself.
    """

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        if path is not None:
            func.__routeros_path__ = path
        func.bind = partial(bind, func)
        return func

    return decorator
