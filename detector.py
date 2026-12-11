from datetime import datetime
from ipaddress import ip_address


FAILURE_THRESHOLD = 5
WINDOW_SECONDS = 300


def extract_failed_ssh_ip(line):
    if not line.startswith("Failed password "):
        return None

    _, separator, source = line.rpartition(" from ")
    words = source.split()
    if not separator or not words:
        return None

    try:
        return str(ip_address(words[0]))
    except ValueError:
        return None


def find_failed_login_burst(times):
    ordered_times = sorted(times)

    for end in range(FAILURE_THRESHOLD - 1, len(ordered_times)):
        first = ordered_times[end - FAILURE_THRESHOLD + 1]
        last = ordered_times[end]

        if (last - first).total_seconds() <= WINDOW_SECONDS:
            return first, last

    return None


def has_failed_login_burst(times):
    return find_failed_login_burst(times) is not None


def print_burst_alert(ip, burst):
    first, last = burst
    print(
        f"ALERT: {ip} had {FAILURE_THRESHOLD} failed SSH logins "
        f"within {WINDOW_SECONDS // 60} minutes. "
        f"First failure: {first.isoformat()} | Last failure: {last.isoformat()}"
    )


def main():
    print("READY")
    failure_times = {}

    with open("sample-ssh.log", encoding="utf-8") as log_file:
        for log_line in log_file:
            try:
                timestamp, message = log_line.split(maxsplit=1)
                event_time = datetime.fromisoformat(timestamp)
            except ValueError:
                continue

            if event_time.tzinfo is None:
                continue

            ip = extract_failed_ssh_ip(message)
            if ip is not None:
                failure_times.setdefault(ip, []).append(event_time)

    for ip, times in failure_times.items():
        burst = find_failed_login_burst(times)
        if burst is not None:
            print_burst_alert(ip, burst)


if __name__ == "__main__":
    main()
