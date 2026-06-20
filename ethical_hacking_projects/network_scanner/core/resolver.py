"""DNS and hostname resolution helpers."""

from __future__ import annotations

import socket
from typing import Dict, Optional


def resolve_hostname(hostname: str) -> Optional[str]:
    """Resolve a hostname to an IPv4 address."""
    try:
        return socket.gethostbyname(hostname)
    except socket.gaierror:
        return None


def reverse_dns_lookup(ip: str) -> Optional[str]:
    """Return the PTR hostname for an IP address."""
    try:
        hostname, _, _ = socket.gethostbyaddr(ip)
        return hostname
    except (socket.herror, socket.gaierror):
        return None


def get_detailed_host_info(ip: str) -> Dict[str, Optional[str]]:
    """Return reverse and forward DNS details for an IP address."""
    result: Dict[str, Optional[str]] = {
        "ip": ip,
        "rdns_hostname": None,
        "fwdns_ip": None,
        "is_valid": True,
    }

    try:
        hostname, _, _ = socket.gethostbyaddr(ip)
        result["rdns_hostname"] = hostname
        try:
            fwd_ip = socket.gethostbyname(hostname)
            result["fwdns_ip"] = fwd_ip
            if fwd_ip != ip:
                result["is_valid"] = False
                result["rdns_hostname"] = f"{hostname} (forward DNS mismatch: resolves to {fwd_ip})"
        except socket.gaierror:
            result["fwdns_ip"] = None
    except (socket.herror, socket.gaierror):
        pass

    return result

