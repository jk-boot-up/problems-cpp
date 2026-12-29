#!/usr/bin/env python3
"""Builds and tests many projects at the same time.

Usage: python3 tools/test_all.py [--jobs N] [--target sanitize] [folder patterns such as '0001-*']
"""
import argparse
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(project, target):
    r = subprocess.run(["make", "-s", target], cwd=project, capture_output=True, text=True, errors="replace")
    out = r.stdout + r.stderr
    return project.relative_to(ROOT), r.returncode == 0 and "warning:" not in out, out


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--jobs", type=int, default=os.cpu_count())
    a.add_argument("--target", default="test")
    a.add_argument("patterns", nargs="*", default=["*"])
    args = a.parse_args()
    projects = sorted({m.parent for pat in args.patterns or ["*"] for m in ROOT.glob(f"{pat}/v*/Makefile")})
    if not projects:
        sys.exit("no project matches")
    start, failed = time.time(), []
    with ThreadPoolExecutor(args.jobs) as pool:
        jobs = [pool.submit(run, p, args.target) for p in projects]
        for n, job in enumerate(as_completed(jobs), 1):
            name, ok, out = job.result()
            if not ok:
                failed.append(str(name))
                print(f"FAILED {name}\n{out}", flush=True)
            if n % 100 == 0:
                print(f"{n} of {len(projects)} projects, {time.time() - start:.0f} s", flush=True)
    print(f"{len(projects) - len(failed)} of {len(projects)} projects passed")
    if failed:
        sys.exit("failed: " + ", ".join(sorted(failed)))


if __name__ == "__main__":
    main()
