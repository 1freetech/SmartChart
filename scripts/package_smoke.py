"""Run the packaged application's actual Tkinter, import and export self-test."""
from __future__ import annotations

import argparse
import os
import signal
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("executable", type=Path)
    parser.add_argument("--seconds", type=float, default=60)
    args = parser.parse_args()
    if args.seconds <= 0:
        parser.error("--seconds must be positive")
    binary = args.executable.resolve()
    if not binary.is_file():
        parser.error(f"Missing packaged executable: {binary}")
    with TemporaryDirectory() as directory:
        report = Path(directory) / "result.txt"
        proc = subprocess.Popen([str(binary), "--self-test", str(report)],
                                cwd=directory, stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL,
                                start_new_session=sys.platform != "win32")
        try:
            code = proc.wait(timeout=args.seconds)
        except subprocess.TimeoutExpired:
            if sys.platform == "win32":
                subprocess.run(["taskkill", "/T", "/F", "/PID", str(proc.pid)],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                               timeout=15, check=False)
            else:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            if proc.poll() is None:
                proc.kill()
            proc.wait(timeout=8)
            print("Packaged GUI self-test timed out", file=sys.stderr)
            return 1
        result = report.read_text(encoding="utf-8").strip() if report.is_file() else "Missing self-test report"
        if code != 0 or result != "PASS":
            print(f"Packaged GUI self-test failed (exit {code}): {result}", file=sys.stderr)
            return 1
        print(f"Packaged GUI self-test passed: {binary.name}")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
