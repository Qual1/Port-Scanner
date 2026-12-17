# Port Scanner

A fast multithreaded Python 3 port scanner built with the standard library. Scans for open ports, identifies services, and optionally grabs banners.

## Requirements

No external dependencies.

## Usage

```bash
# Scan default ports 1-1024
python3 port_scanner.py -t 192.168.1.1

# Scan a custom range
python3 port_scanner.py -t 192.168.1.1 -p 1-65535

# Scan specific ports
python3 port_scanner.py -t 192.168.1.1 -p 22,80,443,8080

# Grab service banners
python3 port_scanner.py -t 192.168.1.1 -p 1-1024 -b

# Custom threads and timeout
python3 port_scanner.py -t 192.168.1.1 -p 1-65535 -T 200 --timeout 0.5
```

| Argument | Description |
|---|---|
| `-t`, `--target` | Target IP or hostname |
| `-p`, `--ports` | Port range or list (default: `1-1024`) |
| `-T`, `--threads` | Number of threads (default: `100`) |
| `--timeout` | Connection timeout in seconds (default: `1.0`) |
| `-b`, `--banner` | Grab service banners from open ports |

## Example output

```
=======================================================
  Target   : 192.168.1.1 (192.168.1.1)
  Ports    : 1-1024
  Threads  : 100
  Started  : 2024-01-01 12:00:00
=======================================================

  [+] 22     OPEN    SSH
  [+] 80     OPEN    HTTP  |  HTTP/1.1 200 OK
  [+] 443    OPEN    HTTPS

[*] Scan complete. 3 open port(s) found.
```
