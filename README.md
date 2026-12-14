# 🛡️ System Health & Security Monitor

An automated Python tool designed for basic system health checks and local network security auditing. Built as part of my hands-on preparation in **DevSecOps, System Administration, and Cybersecurity**.

## 🚀 Features
* **System & Network Diagnostics:** Automatically detects OS details, hostname, and local IP address.
* **Storage Health Monitoring:** Tracks available disk space and triggers warnings when storage drops below safe thresholds.
* **Security Port Auditing:** Scans critical TCP ports (SSH, RDP, SMB, Telnet, HTTP/S) on the local interface to identify potential attack surfaces.
* **Automated Logging:** Appends timestamped audit reports into `audit_log.txt` for continuous tracking.

## 🛠️ How to Run
```bash
python monitor.py
```
