from datetime import datetime



def extract_failed_ssh_ip(line):
    if not line.startswith("Failed password "):
        return None 
        
    words = line.split()
    from_index = words.index("from")
    return words[from_index + 1]

def has_failed_login_burst(times):
    times = sorted(times)
    
    for end in range(4, len(times)):
        elapsed = times[end] - times[end - 4]
        if elapsed.total_seconds() <= 300: 
            return True

    return False


if __name__ == "__main__":
    print("READY")
    failure_times = {}

    with open("sample-ssh.log", encoding="utf-8") as log_file: 
        for my_logs in log_file:
            if not my_logs.strip():
                continue
 
            timestamp, message = my_logs.split(maxsplit=1)
            event_time = datetime.fromisoformat(timestamp)
            ip = extract_failed_ssh_ip(message)

            if ip is not None:
                failure_times.setdefault(ip, []).append(event_time)

  
        for ip, times in failure_times.items():
            if has_failed_login_burst(times):
                print(f"ALERT: {ip} had 5 failed SSH logins within 5 minutes.")
