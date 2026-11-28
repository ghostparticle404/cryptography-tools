import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def run_tool(path, *inputs):
    return subprocess.run([sys.executable, str(ROOT / path)], input="\n".join(map(str, inputs))+"\n", text=True, capture_output=True, cwd=ROOT, timeout=30)
