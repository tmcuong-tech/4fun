"""Port scanning logic."""

from __future__ import annotations

import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from typing import List, Tuple

from network_scanner.core.services import get_service_name


def grab_banner(sock: socket.socket, port: int) -> str:
    """Try to read a service banner from a connected socket."""
    try:
        if port in [21, 22, 23, 25, 110, 143, 443]:
            sock.send(b"\n")
        elif port == 80:
            sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
        elif port == 8080:
            sock.send(b"GET / HTTP/1.0\r\n\r\n")
        elif port == 3306:
            sock.send(b"\x00\x00\x00\x00")

        banner = sock.recv(1024).decode("utf-8", errors="ignore").strip()
        return banner[:200] if banner else "Unknown service"
    except Exception:
        return "Unknown service"


def scan_port(ip: str, port: int, timeout: float = 2.0) -> Tuple[int, bool, str, float]:
    """Scan a single TCP port."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)

        start_time = datetime.now()
        result = sock.connect_ex((ip, port))
        end_time = datetime.now()
        response_time = (end_time - start_time).total_seconds() * 1000

        if result == 0:
            banner = grab_banner(sock, port)
            sock.close()
            return port, True, banner, response_time

        sock.close()
        return port, False, "", response_time
    except socket.error:
        return port, False, "", 0
    except Exception:
        return port, False, "", 0


def scan_ports(
    ip: str,
    port_list: List[int],
    max_workers: int = 100,
    timeout: float = 2.0,
    verbose: bool = False,
) -> Tuple[List[Tuple[int, str, float]], List[int], float]:
    """Scan multiple ports and return open-port details."""
    print(f"\n[+] Scanning target: {ip}")
    print(f"[+] Ports to scan: {len(port_list)}")
    print(f"[+] Timeout: {timeout}s")
    print(f"[+] Using {max_workers} threads")
    print("-" * 70)

    results: List[Tuple[int, str, float]] = []
    open_ports: List[int] = []
    scanned = 0
    total = len(port_list)
    start_time = datetime.now()

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_port = {executor.submit(scan_port, ip, port, timeout): port for port in port_list}

        for future in as_completed(future_to_port):
            port = future_to_port[future]
            scanned += 1

            try:
                port_num, is_open, banner, response_time = future.result()
                if is_open:
                    results.append((port_num, banner, response_time))
                    open_ports.append(port_num)

                    service_name = get_service_name(port_num)
                    banner_short = banner[:50] if banner else ""
                    print(f"  [+] Port {port_num:<6} {service_name:<12} {banner_short} ({response_time:.1f}ms)")
                else:
                    if verbose and scanned % 20 == 0:
                        print(f"  [Progress] {scanned}/{total} ports scanned...", end="\r")
                    elif scanned % 50 == 0:
                        print(f"  [Progress] {scanned}/{total} ports scanned...", end="\r")
            except Exception as e:
                if verbose:
                    print(f"  [!] Error scanning port {port}: {e}")

    duration = (datetime.now() - start_time).total_seconds()
    print(f"\n[+] Scan complete! {len(open_ports)} open ports found.")
    return results, open_ports, duration

