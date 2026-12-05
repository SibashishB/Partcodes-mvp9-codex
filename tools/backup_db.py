"""Create a consistent SQLite backup and retain a bounded history."""
import os
import sqlite3
from datetime import datetime
from pathlib import Path

base = Path(__file__).resolve().parent.parent
source = Path(os.environ.get("DB_PATH", str(base / "partcodes.db"))).resolve()
target_dir = Path(os.environ.get("BACKUP_DIR", str(source.parent / "backups"))).resolve()
keep = max(1, int(os.environ.get("BACKUP_RETENTION", "30")))

if not source.exists():
    raise SystemExit(f"Database not found: {source}")

target_dir.mkdir(parents=True, exist_ok=True)
stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
target = target_dir / f"partcodes_{stamp}.db"
with sqlite3.connect(source, timeout=30) as src, sqlite3.connect(target) as dst:
    src.backup(dst)

backups = sorted(target_dir.glob("partcodes_*.db"), key=lambda p: p.stat().st_mtime, reverse=True)
for old in backups[keep:]:
    old.unlink()
print(f"Backup created: {target}")
