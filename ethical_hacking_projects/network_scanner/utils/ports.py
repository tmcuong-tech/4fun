"""Port parsing helpers."""

from __future__ import annotations

from typing import List


def parse_port_string(port_str: str) -> List[int]:
    """Parse port strings such as `80,443,8000-8100`."""
    if not port_str:
        return []

    ports = []
    parts = port_str.split(",")

    for part in parts:
        part = part.strip()
        if not part:
            continue

        if "-" in part:
            try:
                start, end = part.split("-")
                start_port = int(start)
                end_port = int(end)

                if start_port > end_port:
                    start_port, end_port = end_port, start_port

                if start_port < 1 or end_port > 65535:
                    print(f"[!] Port {start_port}-{end_port} out of range (1-65535)")
                    continue

                ports.extend(range(start_port, end_port + 1))
            except ValueError:
                print(f"[!] Invalid port range: {part}")
        else:
            try:
                port = int(part)
                if 1 <= port <= 65535:
                    ports.append(port)
                else:
                    print(f"[!] Port {port} out of range (1-65535)")
            except ValueError:
                print(f"[!] Invalid port: {part}")

    return sorted(set(ports))

