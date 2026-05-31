# Real-Time Intrusion Prevention System (IPS) Daemon

A lightweight, real-time Intrusion Prevention System (IPS) written in Python. This tool monitors system logs, detects brute-force attack patterns using regular expressions (Regex), and automatically generates firewall blocking rules via `iptables` when a threshold is breached within a specific time window.

## 🚀 Features
- **Real-Time Log Monitoring:** Tracks log file changes instantly, acting like a native Linux daemon.
- **Time-Window Analysis:** Detects rapid brute-force attempts (e.g., 3 failed logins within 10 seconds).
- **Automated Mitigation:** Automatically triggers system commands to block malicious IPs using `iptables`.
- **Intelligent Tracking:** Uses dynamic dictionaries to track IP histories and auto-cleans expired timestamps.

## 💻 Tech Stack
- **Language:** Python 3.x
- **Libraries:** `re` (Regex matching), `os` (System command execution), `time` (Time tracking)
- **OS Environment:** Linux / WSL2

## 🔧 How to Run

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/python-realtime-ips.git](https://github.com/YOUR_USERNAME/python-realtime-ips.git)
   cd python-realtime-ips

Start the IPS daemon:
python3 detector.py

Simulate an attack by injecting failed logs into your log file from another terminal:
echo "2026-05-31 16:00:00 - WARN - Failed login attempt from IP 5.5.5.5" >> server.log


