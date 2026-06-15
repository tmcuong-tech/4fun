import pyfiglet
import argparse
import socket
import sys
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

print(pyfiglet.figlet_format("PORT SCANNER"))

parser = argparse.ArgumentParser(
    description="Simple Port Scanner"
)

parser.add_argument(
    "-l", "--link",
    required=True,
    help="Target hostname or IP"
)

parser.add_argument(
    "-p", "--port",
    type=int,
    help="Scan a single port"
)

parser.add_argument(
    "-a", "--all",
    action="store_true",
    help="Scan all ports (1-65535)"
)

parser.add_argument(
    "-s", "--start",
    type=int,
    default=1,
    help="Start port"
)

parser.add_argument(
    "-e", "--end",
    type=int,
    default=1024,
    help="End port"
)

parser.add_argument(
    "-t", "--timeout",
    type=float,
    default=0.5,
    help="Connection timeout"
)

parser.add_argument(
    "--threads",
    type=int,
    default=100,
    help="Number of threads"
)

args = parser.parse_args()

try:
    target = socket.gethostbyname(args.link)
except socket.gaierror:
    print("[!] Hostname could not be resolved")
    sys.exit()

if args.all:
    port_start = 1
    port_end = 65535

elif args.port:
    port_start = args.port
    port_end = args.port

else:
    port_start = args.start
    port_end = args.end


print("-" * 60)
print(f"Scanning Target : {args.link}")
print(f"Resolved IP     : {target}")
print(f"Port Range      : {port_start}-{port_end}")
print(f"Threads         : {args.threads}")
print(f"Timeout         : {args.timeout}s")
print(f"Started         : {datetime.now()}")
print("-" * 60)

open_ports = []

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(args.timeout)

        result = s.connect_ex((target, port))

        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "unknown"

            print(f"[OPEN] {port:<6} {service}")
            open_ports.append(port)

        s.close()

    except:
        pass


try:

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        executor.map(
            scan_port,
            range(port_start, port_end + 1)
        )

except KeyboardInterrupt:
    print("\n[!] Scan interrupted by user")
    sys.exit()

print("\n" + "=" * 60)
print("SCAN COMPLETE")
print("=" * 60)

print(f"Finished   : {datetime.now()}")
print(f"Open Ports : {len(open_ports)}")

if open_ports:
    print("Ports       :", ", ".join(map(str, sorted(open_ports))))