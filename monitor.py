import platform
import shutil
import socket
from datetime import datetime

# רשימת פורטים רגישים שכדאי לבדוק אם הם פתוחים במחשב
CRITICAL_PORTS = {
    21: "FTP (Unencrypted File Transfer)",
    22: "SSH (Remote Access)",
    23: "Telnet (Insecure Remote Access)",
    80: "HTTP (Web Server)",
    443: "HTTPS (Secure Web)",
    445: "SMB (Windows File Sharing)",
    3389: "RDP (Remote Desktop)"
}

def scan_local_ports(ip):
    open_ports = []
    for port, service in CRITICAL_PORTS.items():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.3)
        result = sock.connect_ex((ip, port))
        if result == 0:
            open_ports.append(f"Port {port} ({service})")
        sock.close()
    return open_ports

def run_audit():
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    total, used, free = shutil.disk_usage("/")
    free_gb = free // (2**30)
    total_gb = total // (2**30)

    report_lines = [
        f"=== System Health & Security Audit ({timestamp}) ===",
        f"[*] OS: {platform.system()} {platform.release()}",
        f"[*] Hostname: {hostname} | Local IP: {local_ip}",
        f"[*] Disk Space: {free_gb} GB free / {total_gb} GB total",
        "[!] WARNING: Low disk space!" if free_gb < 15 else "[+] Disk Status: HEALTHY",
        "\n--- Local Security Port Scan ---"
    ]

    open_ports = scan_local_ports(local_ip)
    if open_ports:
        for p in open_ports:
            report_lines.append(f"[!] OPEN PORT DETECTED: {p}")
    else:
        report_lines.append("[+] No critical open ports detected on local interface.")

    report_text = "\n".join(report_lines)
    print(report_text)

    # שמירת הדו"ח לקובץ לוג (Log) כמו במערכות אמיתיות
    with open("audit_log.txt", "a", encoding="utf-8") as log_file:
        log_file.write(report_text + "\n" + "="*50 + "\n")
    print("\n[+] Report saved to audit_log.txt")

if __name__ == "__main__":
    run_audit()
