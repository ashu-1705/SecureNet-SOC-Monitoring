from .config import settings
from .parser import parse_log_text
from .detector import detect_brute_force
from .database import init_db, insert_events, insert_alerts

def collect_text(text):
    init_db()
    events = parse_log_text(text)
    insert_events(events)
    alerts = detect_brute_force(events, settings.threshold, settings.window_minutes)
    insert_alerts(alerts)
    return {"parsed": len(events), "alerts": alerts}

def collect_file(path):
    if not path.exists():
        raise FileNotFoundError(f"Log file not found: {path}")
    return collect_text(path.read_text(encoding="utf-8", errors="replace"))
