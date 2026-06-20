# Network Scanner

`Network Scanner` is a Python port scanning tool with support for:
- scanning an IP address or hostname
- parsing port ranges like `80,443,8080-8090`
- optional ping check before scanning
- DNS and reverse DNS lookup
- text or JSON reports
- saving results to a file

## Project Structure

```text
network_scanner/
├── scanner.py                 # Entry point
├── requirements.txt           # Dependencies
│
├── core/
│   ├── __init__.py
│   ├── scanner.py             # Port scanning logic
│   ├── resolver.py            # DNS / hostname / SSL lookup
│   ├── ping.py                # Ping utilities
│   └── services.py            # Service names
│
├── utils/
│   ├── __init__.py
│   ├── ports.py               # Parse port string
│   ├── validator.py           # Validate args
│   └── output.py              # Save file
│
├── reports/
│   ├── __init__.py
│   ├── text_report.py         # Text report generator
│   └── json_report.py         # JSON report generator
│
└── cli/
    ├── __init__.py
    └── arguments.py           # Argument parser
```

## Module Overview

### `scanner.py`
- Main entry point of the application.
- Parses CLI arguments.
- Coordinates validation, resolution, pinging, scanning, report generation, and file output.

### `core/scanner.py`
- Contains the TCP port scanning logic.
- Uses `ThreadPoolExecutor` for concurrent scanning.
- Attempts to grab banners from common services.

### `core/resolver.py`
- Resolves hostnames to IP addresses.
- Performs reverse DNS lookup from IP to hostname.
- Provides detailed DNS information when needed.

### `core/ping.py`
- Checks whether a host responds to `ping`.

### `core/services.py`
- Maps common ports to service names such as `80 -> HTTP` and `443 -> HTTPS`.

### `utils/ports.py`
- Parses port strings such as:
  - `80`
  - `80,443,8080`
  - `1-1000`
  - `22,80,443,8080-8090`

### `utils/validator.py`
- Validates IP addresses.
- Validates port string format.
- Validates thread count and timeout values.

### `utils/output.py`
- Saves report content to a file.

### `reports/text_report.py`
- Generates a human-readable text report.

### `reports/json_report.py`
- Generates a JSON report for automation or downstream parsing.

### `cli/arguments.py`
- Defines the command-line arguments using `argparse`.

## Requirements

This project currently uses only Python standard library modules, so no third-party packages are required.

The file `network_scanner/requirements.txt` is kept for future dependency management.

## How to Run

Run from the project root:

```powershell
python network_scanner.py -u google.com -p 80,443
```

Or run the package entry point directly:

```powershell
python network_scanner\scanner.py -u google.com -p 80,443
```

## Usage Examples

Scan a single IP:

```powershell
python network_scanner.py -ip 8.8.8.8 -p 53,80,443
```

Scan a port range:

```powershell
python network_scanner.py -u 192.168.1.1 -p 1-1000
```

Save a text report:

```powershell
python network_scanner.py -u example.com -p 80,443 -o result.txt
```

Export JSON output:

```powershell
python network_scanner.py -u example.com -p 80,443 --json -o report.json
```

Skip ping check:

```powershell
python network_scanner.py -u example.com -p 80,443 --no-ping
```

Use more threads and a longer timeout:

```powershell
python network_scanner.py -u example.com -p 1-1000 --threads 200 --timeout 3
```

## Main Arguments

- `-u`, `--url`: target hostname or IP
- `-ip`, `--ipaddress`: target IP address only
- `-p`, `--port`: list of ports or a port range
- `-o`, `--out`: output file
- `--threads`: number of worker threads
- `--timeout`: connection timeout in seconds
- `--no-ping`: skip ping check
- `--verbose`: show more detailed progress
- `--json`: output in JSON format

## Notes

- If you provide a hostname, the tool resolves it to an IP address before scanning.
- If you provide an IP address, the tool attempts a reverse DNS lookup to find the hostname.
- Some hosts may block ping, so `--no-ping` is useful for firewalled targets or internal networks.

