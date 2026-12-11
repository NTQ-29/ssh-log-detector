import json
import sys
from collections import deque
from datetime import datetime, timedelta, timezone

from detector import (
    FAILURE_THRESHOLD,
    extract_failed_ssh_ip,
    find_failed_login_burst,
    print_burst_alert,
)


UTC_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)


def main():
    failure_times = {}

    for journal_line in sys.stdin:
        try:
            entry = json.loads(journal_line)
            message = entry["MESSAGE"]
            timestamp_us = int(entry["__REALTIME_TIMESTAMP"])
            event_time = UTC_EPOCH + timedelta(microseconds=timestamp_us)
        except (KeyError, TypeError, ValueError, OverflowError):
            continue

        if not isinstance(message, str):
            continue

        ip = extract_failed_ssh_ip(message)
        if ip is None:
            continue

        times = failure_times.setdefault(ip, deque(maxlen=FAILURE_THRESHOLD))
        previous_burst = find_failed_login_burst(times)

        times.append(event_time)
        current_burst = find_failed_login_burst(times)

        if current_burst is not None and previous_burst is None:
            print_burst_alert(ip, current_burst)


if __name__ == "__main__":
    main()
