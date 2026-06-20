"""Argument validation."""

from __future__ import annotations

import ipaddress


def validate_args(args):
    """Validate parsed CLI arguments."""
    errors = []

    if args.ipaddress:
        try:
            ipaddress.ip_address(args.ipaddress)
        except ValueError:
            errors.append(f"Invalid IP address format: {args.ipaddress}")

    if args.port:
        if not args.port.replace(",", "").replace("-", "").replace(" ", "").isdigit():
            errors.append(f"Invalid port format: {args.port}")

    if args.threads < 1 or args.threads > 1000:
        errors.append("Threads must be between 1 and 1000")

    if args.timeout < 0.1 or args.timeout > 60:
        errors.append("Timeout must be between 0.1 and 60 seconds")

    return errors

