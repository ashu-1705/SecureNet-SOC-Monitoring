from collections import defaultdict
from datetime import datetime, timedelta
from .risk import calculate_risk

def detect_brute_force(events, threshold=5, window_minutes=10):
    grouped = defaultdict(list)
    for event in events:
        try:
            grouped[event["source_ip"]].append((datetime.fromisoformat(event["event_time"]), event))
        except (KeyError, ValueError, TypeError):
            continue
    alerts = []
    window = timedelta(minutes=window_minutes)
    for ip, rows in grouped.items():
        rows.sort(key=lambda x: x[0])
        left = 0
        for right, (now, _) in enumerate(rows):
            while left <= right and now - rows[left][0] > window:
                left += 1
            count = right - left + 1
            if count >= threshold:
                alerts.append({
                    "source_ip": ip, "failed_attempts": count,
                    "first_seen": rows[left][0].isoformat(sep=" "),
                    "last_seen": now.isoformat(sep=" "),
                    "description": f"{count} failed SSH logins from {ip} within {window_minutes} minutes",
                    **calculate_risk(count, threshold)
                })
                break
    return alerts
