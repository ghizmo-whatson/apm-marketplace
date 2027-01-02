"""Measure the interval from the first ledger entry to the evidence commit."""

import subprocess
import sys
from datetime import datetime, timedelta, timezone


def measure(ledger, end):
    start = previous = waiting = None
    paused = timedelta()
    for line in ledger.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        stamp, _, action, _ = (cell.strip() for cell in line.strip("| ").split("|", 3))
        if stamp == "Time (UTC)" or not stamp.strip("-: "):
            continue
        at = datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        if (previous and at < previous) or at > end:
            raise ValueError("timestamps out of order")
        start = start or at
        previous = at
        if action.startswith("Waiting for an answer to"):
            if waiting:
                raise ValueError("overlapping waits")
            waiting = at
        elif action.startswith("Assumed ") and not waiting:
            continue  # An open review question doesn't pause delivery.
        elif action.startswith(("Answer received from ", "Assumed ")):
            if not waiting:
                raise ValueError("decision without a wait")
            paused += at - waiting
            waiting = None
    if not start or waiting:
        raise ValueError("empty ledger or unanswered question")
    return start, end - start, paused


def main(number, ref="HEAD"):
    def git(*args):
        return subprocess.check_output(["git", "show", *args], text=True)

    ledger = git(f"{ref}:.verification/issue-{number}/ledger.md")
    end = datetime.fromtimestamp(int(git("-s", "--format=%ct", ref)), timezone.utc)
    start, elapsed, paused = measure(ledger, end)
    print(f"First ledger entry {start.isoformat()} to evidence commit {end.isoformat()}")
    print(f"Elapsed {elapsed}, waiting {paused}, excluding waits {elapsed - paused}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("Usage: python3 timing.py <issue-number>")
    try:
        main(sys.argv[1])
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Timing unknown: {error}")
