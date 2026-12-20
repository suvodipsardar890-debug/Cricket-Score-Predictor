"""Launcher for the Cricket Score Predictor desktop app.

Run from the repository root:  python run_app.py
"""
import multiprocessing
from pathlib import Path
import sys
import time

_PROCESS_START = time.perf_counter()

# Make `src/` importable when running directly from source.
if not getattr(sys, "frozen", False):
    sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from cricket_predictor.gui.startup_timing import log_stage, mark_process_start  # noqa: E402

mark_process_start(_PROCESS_START)

from cricket_predictor.gui.app import run  # noqa: E402

log_stage("after imports", "run_app top-level imports")

if __name__ == "__main__":
    multiprocessing.freeze_support()
    sys.exit(run())
