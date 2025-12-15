import os
import shutil
from pathlib import Path

TARGETS = {"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", ".DS_Store", "node_modules", "dist", "build"}

def cleanup(root: Path) -> int:
    removed = 0
    for p in root.rglob("*"):
        if p.name in TARGETS:
            if p.is_dir():
                shutil.rmtree(p, ignore_errors=True)
                removed += 1
            else:
                try:
                    p.unlink()
                    removed += 1
                except FileNotFoundError:
                    pass
    return removed

if __name__ == "__main__":
    root = Path(os.getcwd())
    count = cleanup(root)
    print(f"✅ Removed {count} junk item(s) from: {root}")
