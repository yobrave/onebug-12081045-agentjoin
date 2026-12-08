import os
import sys
from pathlib import Path

MAX_CHARS = 160


class Hook:
    def __init__(self, folder: Path):
        self.folder = folder
        self.raw = ""

    def read(self):
        source = self.folder / "entry.txt"
        self.raw = source.read_text(encoding="utf-8").strip()
        return self

    def audit(self):
        if len(self.raw) == 0 or self.raw.isspace():
            raise SystemExit("empty hook")
        if len(self.raw) > MAX_CHARS:
            raise SystemExit(f"hook is {len(self.raw)} chars, cap is {MAX_CHARS}")
        return self

    def publish(self):
        target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        target.mkdir(parents=True, exist_ok=True)
        dest = target / "entry.txt"
        dest.write_text(self.raw, encoding="utf-8")
        return dest


if __name__ == "__main__":
    hook = Hook(Path(__file__).resolve().parent).read().audit()
    where = hook.publish()
    print(f"hook ok: {len(hook.raw)} chars at {where}")
    sys.exit(0)
