import re
from datetime import datetime

PATTERN = re.compile(
    r"^(?P<month>[A-Z][a-z]{2})\s+(?P<day>\d{1,2})\s+"
    r"(?P<time>\d{2}:\d{2}:\d{2})\s+(?P<host>\S+)\s+"
    r"sshd(?:\[\d+\])?:\s+Failed password for "
    r"(?:(?:invalid user)\s+)?(?P<username>\S+)\s+from "
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+port\s+(?P<port>\d+)"
)
MONTHS = dict(zip(
    ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],
    range(1,13)
))

def parse_failed_login(line, year=None):
    match = PATTERN.search(line.strip())
    if not match:
        return None
    v = match.groupdict()
    try:
        stamp = datetime.strptime(
            f"{year or datetime.now().year}-{MONTHS[v['month']]:02d}-{int(v['day']):02d} {v['time']}",
            "%Y-%m-%d %H:%M:%S"
        )
        octets = [int(x) for x in v["ip"].split(".")]
        port = int(v["port"])
        if any(x > 255 for x in octets) or not 0 <= port <= 65535:
            return None
    except (ValueError, KeyError):
        return None
    return {
        "event_time": stamp.isoformat(sep=" "),
        "hostname": v["host"],
        "username": v["username"],
        "source_ip": v["ip"],
        "source_port": port,
        "event_type": "SSH_FAILED_LOGIN",
        "raw_log": line.strip()
    }

def parse_log_text(text):
    return [e for line in text.splitlines() if (e := parse_failed_login(line))]
