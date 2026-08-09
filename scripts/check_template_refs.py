"""Static check: every render_template() call in app.py must reference a
file that actually exists in templates/. This is exactly the class of bug
that shipped in this repo before (routes pointing at files that had been
renamed or moved into templates/ without updating the reference) — cheap
enough to run on every push instead of finding it by hand.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP_PY = ROOT / "app.py"
TEMPLATES_DIR = ROOT / "templates"

PATTERN = re.compile(r"render_template\(\s*['\"]([^'\"]+)['\"]")


def main():
    source = APP_PY.read_text(encoding="utf-8")
    referenced = sorted(set(PATTERN.findall(source)))
    missing = [name for name in referenced if not (TEMPLATES_DIR / name).exists()]

    if missing:
        print("Missing templates referenced in app.py:")
        for name in missing:
            print(f"  - {name}")
        sys.exit(1)

    print(f"OK: all {len(referenced)} render_template() targets exist in templates/")


if __name__ == "__main__":
    main()
