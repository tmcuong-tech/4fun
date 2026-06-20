"""Command line argument parser."""

from __future__ import annotations

import argparse


def create_parser():
    """Create the CLI parser."""
    parser = argparse.ArgumentParser(
        description="Network Scanner Tool - Port and Network Scanner",
        epilog="""
Examples:
  python scanner.py -u 192.168.1.1 -p 80
  python scanner.py -u google.com -p 80,443,8080
  python scanner.py -ip 8.8.8.8 -p 1-1000 -o result.txt
  python scanner.py -ip 192.168.1.1 -p 22,80,443,8080-8090 --threads 200 --timeout 3
        """,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    target_group = parser.add_mutually_exclusive_group(required=True)
    target_group.add_argument(
        "-u",
        "--url",
        help="Target IP address or domain name to scan",
        metavar="<target>",
    )
    target_group.add_argument(
        "-ip",
        "--ipaddress",
        help="Target IP address to scan (alternative to -u)",
        metavar="<ip>",
    )

    parser.add_argument(
        "-p",
        "--port",
        help="Ports to scan. Examples: 80, 22-25, 80,443,8080 (default: 1-1000)",
        default="1-1000",
        metavar="<ports>",
    )
    parser.add_argument(
        "-o",
        "--out",
        help="Save results to file (default: print to console)",
        metavar="<file>",
        dest="out_file",
    )
    parser.add_argument(
        "--threads",
        help="Maximum number of threads (default: 100)",
        type=int,
        default=100,
        metavar="<number>",
    )
    parser.add_argument(
        "--timeout",
        help="Connection timeout in seconds (default: 2)",
        type=float,
        default=2.0,
        metavar="<seconds>",
    )
    parser.add_argument("--no-ping", help="Skip ping check before scanning", action="store_true")
    parser.add_argument("--verbose", help="Show detailed output", action="store_true")
    parser.add_argument("--json", help="Output results in JSON format", action="store_true")

    return parser

