"""JSON report generator."""

from __future__ import annotations

import json
import socket
from datetime import datetime
from typing import List, Optional, Tuple

from network_scanner.core.services import get_service_name
from network_scanner.utils.ports import parse_port_string


def generate_json_report(
    ip: str,
    results: List[Tuple[int, str, float]],
    duration: float,
    scan_time: datetime,
    args,
    original_input: str,
    input_type: str,
    resolved_hostname: Optional[str] = None,
) -> str:
    """Generate a JSON report."""
    report_data = {
        "original_input": original_input,
        "input_type": input_type,
        "resolved_ip": ip,
        "scan_time": scan_time.isoformat(),
        "duration": round(duration, 2),
        "ports_scanned": len(parse_port_string(args.port)),
        "parameters": {
            "timeout": args.timeout,
            "threads": args.threads,
            "port_string": args.port,
        },
        "open_ports": [
            {
                "port": port,
                "service": get_service_name(port),
                "banner": banner,
                "response_time_ms": round(response_time, 1),
            }
            for port, banner, response_time in sorted(results)
        ],
        "summary": {
            "total_open": len(results),
        },
    }

    if input_type == "ip":
        report_data["resolved_hostname"] = resolved_hostname if resolved_hostname else None
        if resolved_hostname:
            try:
                verified_ip = socket.gethostbyname(resolved_hostname)
                report_data["dns_verified"] = verified_ip == ip
                report_data["dns_forward_ip"] = verified_ip
            except Exception:
                report_data["dns_verified"] = False
                report_data["dns_forward_ip"] = None
    else:
        if resolved_hostname:
            report_data["resolved_hostname_from_ip"] = resolved_hostname

    return json.dumps(report_data, indent=2, ensure_ascii=False)

