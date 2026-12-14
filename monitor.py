import platform
import shutil
import socket
from datetime import datetime

def check_system_health():
    print(f"=== System Health & Security Report ({datetime.now().strftime('%Y-%m-%d %H:%M:%S')}) ===")
    
    # 1. System Info
    print(f"[*] OS: {platform.system()} {platform.release()}")
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    print(f"[*] Hostname: {hostname} | Local IP: {local_ip}")

    # 2. Disk Space Check
    total, used, free = shutil.disk_usage("/")
    free_gb = free // (2**30)
    total_gb = total // (2**30)
    print(f"[*] Disk Space: {free_gb} GB free out of {total_gb} GB")
    
    if free_gb < 15:
        print("[!] WARNING: Low disk space detected!")
    else:
        print("[+] Disk space status: HEALTHY")

if __name__ == "__main__":
    check_system_health()
