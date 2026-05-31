import re
import os
import time

LOG_FILE_PATH = "server.log"
THRESHOLD = 3
TIME_WINDOW = 10  # חלון זמן בשניות

def block_ip(ip):
    """חסימת ה-IP בחומת האש"""
    print(f"\n[+!!!+] ALERT: Executing firewall rule to block {ip}!")
    command = f"echo 'sudo iptables -A INPUT -s {ip} -j DROP'"
    os.system(command)
    print(f"[V] IP {ip} has been blocked successfully.\n")

def monitor_logs():
    # מילון שישמור רשימה של זמני הניסיונות לכל IP
    # מבנה: { ip: [timestamp1, timestamp2, ...] }
    ip_history = {}

    print("[*] IPS Daemon Started. Monitoring logs in REAL-TIME...")
    print("[*] Press Ctrl+C to stop.")

    # פתיחת הקובץ ומעבר לסופו (כמו פקודת tail -f)
    with open(LOG_FILE_PATH, "r") as file:
        file.seek(0, os.SEEK_END)  # מדלג על היסטוריית הלוגים הישנה

        while True:
            line = file.readline()
            if not line:
                time.sleep(0.1)  # מחכה שבריר שנייה לשורות חדשות
                continue

            # אם הגיעה שורה חדשה, בודקים אם היא ניסיון כושל
            if "Failed login attempt" in line:
                ip_match = re.search(r"from IP (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})", line)
                if ip_match:
                    ip = ip_match.group(1)
                    current_time = time.time()

                    # הוספת הזמן הנוכחי להיסטוריה של ה-IP הזה
                    if ip not in ip_history:
                        ip_history[ip] = []
                    ip_history[ip].append(current_time)

                    # ניקוי ניסיונות ישנים שיצאו מחלון הזמן (מעל 10 שניות)
                    ip_history[ip] = [t for t in ip_history[ip] if current_time - t <= TIME_WINDOW]

                    print(f"[-] Detected failed attempt from {ip}. (Total in last {TIME_WINDOW}s: {len(ip_history[ip])})")

                    # בדיקה האם כמות הניסיונות בחלון הזמן עברה את הרף
                    if len(ip_history[ip]) >= THRESHOLD:
                        block_ip(ip)
                        # מנקים את ההיסטוריה שלו לאחר החסימה כדי לא לחסום שוב בלולאה
                        ip_history[ip] = []

if __name__ == "__main__":
    try:
        monitor_logs()
    except KeyboardInterrupt:
        print("\n[*] Stopping IPS Daemon. Goodbye!")
