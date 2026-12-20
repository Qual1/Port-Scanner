# 🔌 Port Scanner

A fast, multithreaded **Python 3** TCP port scanner built with the standard library that discovers open ports, identifies common services, and optionally grabs service banners.

## ✨ What It Does

* **Multithreaded Port Probing:** Scans ports concurrently using configurable worker threads (`-T`) for fast reconnaissance.

* **Flexible Port Selection:** Supports default ranges (`1-1024`), custom ranges (`1-65535`), or comma-separated port lists (`22,80,443,8080`).

* **Service Identification:** Maps open ports to known services and displays a clean summary.

* **Optional Banner Grabbing:** Attempts to read service banners (`-b`) from open ports for extra context.

* **Timeout Tuning:** Allows adjusting socket connection timeouts (`--timeout`) for responsive or high-latency targets.

## 🛠️ Requirements

* **🐍 Python:** Python 3

* **📦 Dependencies:** None — uses the Python standard library only.

## 🚀 Usage

Scan default ports, custom ranges, specific ports, or enable banner grabbing:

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

| Flag | Option | Description |
| :--- | :--- | :--- |
| 🎯 `-t` | `--target` | Target IP address or hostname |
| 🔢 `-p` | `--ports` | Port range or comma-separated list (default: `1-1024`) |
| 🧵 `-T` | `--threads` | Number of worker threads (default: `100`) |
| ⏱️ `--timeout` | `--timeout` | Connection timeout in seconds (default: `1.0`) |
| 🏷️ `-b` | `--banner` | Grab service banners from open ports |

## 🖥️ Example Output

```text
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

## 📝 Notes

* 🔒 **Authorized Testing Only:** Only scan hosts and networks you own or have explicit authorization to test.

* ⚡ **Network Impact:** High thread counts (`-T`) or full `1-65535` scans can trigger firewalls, IDS/IPS alerts, or rate limits.