#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Entry point for the network scanner."""

from __future__ import annotations

import ipaddress
import sys
from datetime import datetime

if __package__ in (None, ""):
    from pathlib import Path

    package_root = Path(__file__).resolve().parent
    sys.path.insert(0, str(package_root.parent))

from network_scanner.cli.arguments import create_parser
from network_scanner.core.ping import ping_host
from network_scanner.core.resolver import reverse_dns_lookup, resolve_hostname
from network_scanner.core.scanner import scan_ports
from network_scanner.reports.json_report import generate_json_report
from network_scanner.reports.text_report import generate_text_report
from network_scanner.utils.output import save_output
from network_scanner.utils.ports import parse_port_string
from network_scanner.utils.validator import validate_args


def main() -> None:
    """Main application flow."""
    parser = create_parser()
    args = parser.parse_args()

    errors = validate_args(args)
    if errors:
        print("[!] Validation errors:")
        for error in errors:
            print(f"    - {error}")
        sys.exit(1)

    port_list = parse_port_string(args.port)
    if not port_list:
        print("[!] No valid ports to scan.")
        sys.exit(1)

    original_input = ""
    input_type = ""
    resolved_ip = ""
    resolved_hostname = None
    dns_verified = True

    if args.url:
        original_input = args.url
        input_type = "url"
        try:
            ipaddress.ip_address(original_input)
            resolved_ip = original_input
            print(f"[*] Input is an IP address: {resolved_ip}")
            print("[*] Performing reverse DNS lookup...")
            resolved_hostname = reverse_dns_lookup(resolved_ip)
            if resolved_hostname:
                print(f"[+] Resolved hostname: {resolved_hostname}")
            else:
                print(f"[!] No hostname found for IP: {resolved_ip}")
        except ValueError:
            print(f"[*] Resolving hostname: {original_input}")
            resolved_ip = resolve_hostname(original_input)
            if resolved_ip:
                print(f"[+] Resolved to IP: {resolved_ip}")
                print("[*] Looking up canonical hostname...")
                resolved_hostname = reverse_dns_lookup(resolved_ip)
                if resolved_hostname:
                    print(f"[+] Canonical hostname: {resolved_hostname}")
                    if resolved_hostname.lower() != original_input.lower():
                        print(f"[*] Note: {original_input} resolves to {resolved_ip}")
                        print(f"[*] Reverse DNS shows canonical hostname: {resolved_hostname}")
                else:
                    print(f"[!] No reverse DNS record found for {resolved_ip}")
            else:
                print(f"[!] Cannot resolve hostname: {original_input}")
                sys.exit(1)
    else:
        original_input = args.ipaddress
        input_type = "ip"
        resolved_ip = original_input
        try:
            ipaddress.ip_address(resolved_ip)
        except ValueError:
            print(f"[!] Invalid IP address: {resolved_ip}")
            sys.exit(1)

        print(f"[*] Performing reverse DNS lookup for IP: {original_input}")
        resolved_hostname = reverse_dns_lookup(resolved_ip)
        if resolved_hostname:
            print(f"[+] Resolved hostname: {resolved_hostname}")
            try:
                verified_ip = resolve_hostname(resolved_hostname)
                if verified_ip == resolved_ip:
                    print("[+] DNS verified: Forward and reverse DNS match")
                    dns_verified = True
                else:
                    print(f"[!] DNS mismatch: Hostname resolves to {verified_ip} (not {resolved_ip})")
                    dns_verified = False
            except Exception:
                print(f"[!] Cannot verify forward DNS for {resolved_hostname}")
                dns_verified = False
        else:
            print(f"[!] No hostname found for IP: {original_input}")
            dns_verified = False

    if not args.no_ping:
        print("[*] Checking if host is online...")
        if ping_host(resolved_ip):
            print(f"[+] Host {resolved_ip} is online")
        else:
            print(f"[!] Host {resolved_ip} is offline or unreachable")
            response = input("Continue scan anyway? (y/n): ").lower()
            if response != "y":
                sys.exit(1)

    results, open_ports, duration = scan_ports(
        ip=resolved_ip,
        port_list=port_list,
        max_workers=args.threads,
        timeout=args.timeout,
        verbose=args.verbose,
    )

    scan_time = datetime.now()
    if args.json:
        report = generate_json_report(
            resolved_ip,
            results,
            duration,
            scan_time,
            args,
            original_input,
            input_type,
            resolved_hostname,
        )
    else:
        report = generate_text_report(
            resolved_ip,
            results,
            duration,
            scan_time,
            original_input,
            input_type,
            resolved_hostname,
            dns_verified,
        )

    if args.out_file:
        save_output(report, args.out_file)
        if not args.json:
            print("\n" + "=" * 40)
            print("SUMMARY")
            print("=" * 40)
            print(f"Target Input: {original_input}")
            print(f"Resolved IP: {resolved_ip}")
            if resolved_hostname:
                print(f"Resolved Hostname: {resolved_hostname}")
            print(f"Open ports: {len(results)}")
            print(f"Duration: {duration:.2f}s")
            print(f"Results saved to: {args.out_file}")
    else:
        print("\n" + report)

    print(f"\n[+] Scan completed in {duration:.2f} seconds")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"[!] Unexpected error: {e}")
        sys.exit(1)
