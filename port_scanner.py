#!/usr/bin/env python3

import argparse
import socket
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

# Common ports and their service names
COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 135: "RPC", 139: "NetBIOS", 143: "IMAP",
    443: "HTTPS", 445: "SMB", 993: "IMAPS", 995: "POP3S", 1433: "MSSQL",
    1521: "Oracle", 3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL",
    5900: "VNC", 6379: "Redis", 8080: "HTTP-Alt", 8443: "HTTPS-Alt",
    8888: "HTTP-Alt2", 27017: "MongoDB"
}


def get_arguments():
    parser = argparse.ArgumentParser(description="Scan open ports on a target host")
    parser.add_argument("-t", "--target", dest="target", required=True,
                        help="Target IP address or hostname")
    parser.add_argument("-p", "--ports", dest="ports", default="1-1024",
                        help="Port range to scan, e.g. 1-1024 or 80,443,8080 (default: 1-1024)")
    parser.add_argument("-T", "--threads", dest="threads", type=int, default=100,
                        help="Number of threads (default: 100)")
    parser.add_argument("--timeout", dest="timeout", type=float, default=1.0,
                        help="Connection timeout in seconds (default: 1.0)")
    parser.add_argument("-b", "--banner", dest="banner", action="store_true",
                        help="Grab service banners from open ports")
    return parser.parse_args()


def resolve_target(target):
    try:
        ip = socket.gethostbyname(target)
        return ip
    except socket.gaierror:
        print(f"[-] Could not resolve host: {target}")
        sys.exit(1)


def parse_ports(ports_str):
    ports = []
    for part in ports_str.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-")
            ports.extend(range(int(start), int(end) + 1))
        else:
            ports.append(int(part))
    return ports


def grab_banner(ip, port, timeout):
    try:
        s = socket.socket()
        s.settimeout(timeout)
        s.connect((ip, port))
        s.send(b"HEAD / HTTP/1.0\r\n\r\n")
        banner = s.recv(1024).decode(errors="ignore").strip()
        s.close()
        # Return just the first line
        return banner.split("\n")[0]
    except Exception:
        return None


def scan_port(ip, port, timeout, grab_banner_flag):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        result = s.connect_ex((ip, port))
        s.close()
        if result == 0:
            service = COMMON_PORTS.get(port, "Unknown")
            banner = None
            if grab_banner_flag:
                banner = grab_banner(ip, port, timeout)
            return port, service, banner
        return None
    except Exception:
        return None


def print_result(port, service, banner):
    line = f"  [+] {port:<6} OPEN    {service}"
    if banner:
        line += f"  |  {banner[:60]}"
    print(line)


if __name__ == "__main__":
    options = get_arguments()

    ip = resolve_target(options.target)
    ports = parse_ports(options.ports)

    print(f"\n{'='*55}")
    print(f"  Target   : {options.target} ({ip})")
    print(f"  Ports    : {options.ports}")
    print(f"  Threads  : {options.threads}")
    print(f"  Started  : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*55}\n")

    open_ports = []

    with ThreadPoolExecutor(max_workers=options.threads) as executor:
        futures = {
            executor.submit(scan_port, ip, port, options.timeout, options.banner): port
            for port in ports
        }
        for future in as_completed(futures):
            result = future.result()
            if result:
                port, service, banner = result
                open_ports.append(port)
                print_result(port, service, banner)

    open_ports.sort()
    print(f"\n[*] Scan complete. {len(open_ports)} open port(s) found.")
    print(f"[*] Finished : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
