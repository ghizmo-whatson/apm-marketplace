"""Check the evidence files before the evidence commit. Never edit the run."""

import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote


VIDEO_TYPES = {".webm", ".mp4", ".mov", ".m4v"}


def check_video_links(folder, line_no, evidence, has_video):
    """Check links in one passing runtime row. Only a viewer can check the frame."""
    errors = []
    linked = False
    for label, target in re.findall(r"\[([^\]]*)\]\(([^)]+)\)", evidence):
        if "://" in target:
            continue
        path = Path(unquote(target.strip("<>").split("#", 1)[0]))
        if path.suffix.lower() not in VIDEO_TYPES:
            continue
        linked = True
        if path.is_absolute() or not (folder / path).is_file():
            errors.append(f"report.md:{line_no}: expected a relative link to an existing clip: {target}")
        if not re.search(r"(?<![\w:.])\d+:[0-5]\d(?:\.\d+)?(?![\w:.])", label):
            errors.append(f"report.md:{line_no}: include the checked MM:SS time in the link label for {target}")
    if has_video and not linked:
        # A project may also accept runtime evidence that isn't a video.
        print(f"Warning: report.md:{line_no}: no video link in this row. Check what the project requires.")
    return errors


def table(path, headings):
    """Read the named Markdown table, keeping line numbers for diagnostics."""
    header = None
    rows = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if "|" not in line:
            if header:
                break
            continue
        cells = [s.strip() for s in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if not header:
            names = [s.lower() for s in cells]
            if all(key in names for key in headings):
                header = names
            continue
        if all(re.fullmatch(r":?-{3,}:?", s) for s in cells):
            continue
        if len(cells) != len(header):
            raise ValueError(f"{path.name}:{line_no}: expected {len(header)} cells")
        rows.append((line_no, dict(zip(header, cells))))
    if not rows:
        raise ValueError(f"{path.name}: missing or empty table ({', '.join(headings)})")
    return rows


def warn_chronology(ledger):
    """Flag backwards timestamps while preserving the original ledger."""
    previous = None
    for line, row in ledger:
        stamp = row["time (utc)"]
        try:
            current = datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            print(f"Warning: ledger.md:{line}: invalid UTC timestamp: {stamp}")
            continue
        if previous is not None and current < previous:
            print(f"Warning: ledger.md:{line}: {stamp} precedes {previous_stamp} on line {previous_line}.")
        previous, previous_stamp, previous_line = current, stamp, line


def check_tasks(path, ledger):
    """Checklist errors are fixable. A missing historical row must stay visible."""
    errors = []
    checked = set()
    planned = set()
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        box = re.match(r"^\s*(?:[-*+]|\d+[.)])\s+\[([ xX])\]\s*(.*)", line)
        if not box:
            continue
        if box[1] == " ":
            errors.append(f"tasks.md:{n}: unfinished task: {line.strip()}")
        number = re.match(r"(\d+)[.)]\s+", box[2])
        if not number:
            errors.append(f"tasks.md:{n}: expected a numbered task like '- [x] 1. Review'")
            continue
        task_id = int(number[1])
        if task_id in planned:
            errors.append(f"tasks.md:{n}: duplicate Task {task_id}")
        planned.add(task_id)
        if box[1] != " ":
            checked.add(task_id)
    if not planned:
        errors.append("tasks.md: missing numbered checklist")

    # Only a completion prefix in Action counts. Attempts and references don't.
    completed = Counter()
    task = re.compile(r"\btasks?\s+#?(\d+)\b(?:(?:\s*(?:and|[,&+/])\s*|[–—-])#?(\d+)\b)?", re.I)
    for n, row in ledger:
        action = row["action"]
        numbers = {num for pair in task.findall(action) for num in pair if num}
        if len(numbers) > 1:
            print(f"Warning: ledger.md:{n}: grouped tasks. Preserve the row and disclose it in report.md.")
        elif match := re.match(r"Task (\d+)\b", action):
            completed[int(match[1])] += 1
    for task_id in sorted(checked | completed.keys()):
        count = completed[task_id]
        if task_id not in planned:
            print(f"Warning: ledger.md: Task {task_id} has no matching checkbox.")
        elif task_id in checked and count != 1:
            print(f"Warning: ledger.md: Task {task_id} needs one completion in Action, found {count}.")
    return errors


def check(folder):
    errors = []
    roots = [p.as_posix() for p in (Path.cwd(), Path.home()) if p != p.parent]
    for path in folder.rglob("*"):
        if path.suffix.lower() not in {".log", ".md", ".txt", ".json"} or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace").replace("\\", "/")
        for n, line in enumerate(text.splitlines(), 1):
            if any(root in line for root in roots):
                errors.append(f"{path.relative_to(folder)}:{n}: replace the local path prefix before committing")
                break

    report = table(folder / "report.md", ("criterion", "result", "evidence type", "evidence"))
    has_video = any(p.suffix.lower() in VIDEO_TYPES and p.is_file() for p in folder.rglob("*"))
    decisions = 0
    for n, row in report:
        if row["result"] not in {"Met", "Not met", "Not verified"}:
            errors.append(f"report.md:{n}: invalid Result {row['result']!r}")
        types = {s.strip() for s in row["evidence type"].split(",")}
        if not types <= {"test", "runtime", "static"}:
            errors.append(f"report.md:{n}: invalid Evidence type {row['evidence type']!r}")
        if not row["evidence"]:
            errors.append(f"report.md:{n}: missing evidence or explanation")
        if row["result"] == "Met" and "runtime" in types:
            errors.extend(check_video_links(folder, n, row["evidence"], has_video))
        if row["criterion"].startswith("Decision (assumed)"):
            decisions += 1
            if row["result"] == "Met" and not re.search(r"assumption-bound:\s*\S", row["evidence"]):
                errors.append(f"report.md:{n}: missing assumption-bound label in Evidence")

    ledger = table(folder / "ledger.md", ("time (utc)", "step", "action", "result"))
    warn_chronology(ledger)
    assumptions = sum(row["action"].startswith("Assumed ") for _, row in ledger)
    if decisions != assumptions:
        errors.append(f"report.md: expected {assumptions} Decision (assumed) rows, found {decisions}")
    if not assumptions:
        for n, row in report:
            if "assumption-bound:" in row["evidence"]:
                errors.append(f"report.md:{n}: assumption-bound label without an Assumed entry")
    errors.extend(check_tasks(folder / "tasks.md", ledger))
    return errors


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("Usage: python3 check_run.py <issue-number>")
    try:
        errors = check(Path(".verification") / f"issue-{sys.argv[1]}")
    except (OSError, ValueError) as error:
        sys.exit(str(error))
    if errors:
        sys.exit("\n".join(errors))
    print("No blocking format errors. Disclose any warnings without backfilling the ledger. Review claims separately.")
