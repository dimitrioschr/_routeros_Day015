"""Simple Windows-only script that runs the ping utility via subprocess."""

import subprocess
import sys


def ping(host: str = "8.8.8.8", count: int = 4) -> None:
    if sys.platform != "win32":
        raise RuntimeError("This script only works on Windows.")

    # ping is ping.exe on Windows; -n is the packet count flag
    command = ["ping", "-n", str(count), host]

    try:
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,  # line-buffered so output appears as it arrives
        )
    except FileNotFoundError:
        print("ping.exe not found on this system.")
        return

    assert process.stdout is not None
    # Print each reply line as soon as ping produces it
    for line in process.stdout:
        print(line, end="", flush=True)

    process.wait()

    if process.returncode != 0 and process.stderr:
        print(process.stderr.read(), end="", file=sys.stderr)


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "8.8.8.8"
    ping(target)
