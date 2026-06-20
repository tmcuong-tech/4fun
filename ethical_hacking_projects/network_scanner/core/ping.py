"""Ping utilities."""

from __future__ import annotations

import platform
import subprocess


def ping_host(ip: str) -> bool:
    """Check whether a host responds to a single ping."""
    try:
        param = "-n" if platform.system().lower() == "windows" else "-c"
        command = ["ping", param, "1", ip]
        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=2,
        )
        return result.returncode == 0
    except Exception:
        return False

