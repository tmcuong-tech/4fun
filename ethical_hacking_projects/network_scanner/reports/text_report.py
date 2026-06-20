"""Text report generator."""

from __future__ import annotations

import socket
from datetime import datetime
from typing import List, Optional, Tuple

from network_scanner.core.services import get_service_name


def generate_text_report(
    ip: str,
    results: List[Tuple[int, str, float]],
    duration: float,
    scan_time: datetime,
    original_input: str,
    input_type: str,
    resolved_hostname: Optional[str] = None,
    dns_verified: bool = True,
) -> str:
    """Generate a human-readable report."""
    report = []
    report.append("=" * 80)
    report.append("NETWORK SCAN REPORT".center(80))
    report.append("=" * 80)

    if input_type == "url":
        report.append(f"Input URL/Hostname: {original_input}")
        report.append(f"Resolved IP Address: {ip}")
        if resolved_hostname:
            report.append(f"Resolved Hostname (from IP): {resolved_hostname}")
    else:
        report.append(f"Input IP Address: {original_input}")
        if resolved_hostname:
            report.append(f"Resolved Hostname: {resolved_hostname}")
        else:
            report.append("Resolved Hostname: No hostname found")

        if resolved_hostname:
            try:
                verified_ip = socket.gethostbyname(resolved_hostname)
                if verified_ip != ip:
                    report.append(f"DNS Warning: Hostname resolves to {verified_ip} (not {ip})")
                else:
                    report.append("DNS Verified: Forward and reverse DNS match")
            except Exception:
                pass

    report.append(f"Scan Date: {scan_time.strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"Duration: {duration:.2f} seconds")
    report.append("=" * 80)
    report.append("")

    if results:
        report.append("OPEN PORTS:")
        report.append("-" * 80)
        report.append(f"{'Port':<8} {'Service':<14} {'Response':<12} {'Banner'}")
        report.append("-" * 80)

        for port, banner, response_time in sorted(results):
            service = get_service_name(port)
            report.append(f"{port:<8} {service:<14} {response_time:.1f}ms     {banner}")

        report.append("-" * 80)
        report.append(f"Total open ports: {len(results)}")
    else:
        report.append("[!] No open ports found.")

    report.append("")
    report.append("=" * 80)
    report.append("END OF REPORT".center(80))
    report.append("=" * 80)
    return "\n".join(report)

