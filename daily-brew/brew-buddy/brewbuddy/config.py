import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent
DATA = ROOT / "data"
KB_DIR = ROOT / "kb"
EVAL_DIR = ROOT / "eval"
RESULTS = ROOT / "results"
DEFAULT_MODEL = "gemini-3.5-flash-lite"


def load_env(path=REPO / ".env"):
    """Minimal .env loader; real environment variables take priority."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


def model_name():
    load_env()
    return os.environ.get("GEMINI_MODEL") or DEFAULT_MODEL


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
