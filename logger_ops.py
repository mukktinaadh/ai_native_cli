# logger_ops.py
import csv
import json
from pathlib import Path
from datetime import datetime

LOG_CSV = Path("logs.csv")
LATEST_JSON = Path(".latest.json")

FIELDS = ["timestamp","task","description","status","error","latency_ms","meta"]

def log(task: str, description: str, status: str, error: str = "", latency_ms: float = 0.0, meta: dict = None):
    meta = meta or {}
    row = {
        "timestamp": datetime.utcnow().isoformat(),
        "task": task,
        "description": description,
        "status": status,
        "error": error or "",
        "latency_ms": round(latency_ms, 2),
        "meta": json.dumps(meta)
    }
    exists = LOG_CSV.exists()
    with LOG_CSV.open("a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if not exists:
            writer.writeheader()
        writer.writerow(row)
    with LATEST_JSON.open("w") as f:
        json.dump(row, f, indent=2)
    return row