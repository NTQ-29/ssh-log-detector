import json
import sys
from datetime import datetime, timezone
from detector import extract_failed_ssh_ip, has_failed_login_burst
from collections import deque

failure_times = {}
for journal_line in sys.stdin:
    entry = json.loads(journal_line)
    

    raw_timestamp = entry["__REALTIME_TIMESTAMP"]
    event_time = datetime.fromtimestamp(int(raw_timestamp) / 1_000_000, tz=timezone.utc) 
    ip = extract_failed_ssh_ip(entry["MESSAGE"])

    if ip is not None:
        times = failure_times.setdefault(ip, deque(maxlen=5))
        was_in_burst = has_failed_login_burst(times)
        times.append(event_time)

        if has_failed_login_burst(times):
            print(f"ALERT: {ip} had 5 failed SSH logins within 5 minutes.")
