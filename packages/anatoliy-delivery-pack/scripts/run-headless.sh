#!/usr/bin/env bash
# Start a fresh /deliver-item run from the application's repository root.
set -euo pipefail

stop_run() {
  echo "$1" >&2
  exit 1
}

[[ $# == 1 && ${1:-} =~ ^[1-9][0-9]*$ ]] || stop_run "Usage: run-headless.sh <positive-issue-number>"
n=$1
branch="issue-$n"
out=".verification/$branch/run.json"

root=$(git rev-parse --show-toplevel)
[[ $(pwd -P) == "$root" ]] || stop_run "Run this script from the repository root."
[[ $(git branch --show-current) == main ]] || stop_run "Start a fresh run on main."
changes=$(git status --porcelain --untracked-files=normal)
[[ -z $changes ]] || stop_run "The working tree isn't clean. Check git status before starting."
if git show-ref --verify --quiet "refs/heads/$branch"; then
  stop_run "Local branch $branch already exists. Preserve the previous run first."
fi
[[ ! -e $out ]] || stop_run "Refusing to overwrite $out."

# Keep stdout outside the repository so the skill sees a clean tree.
tmp=$(mktemp)
tools="Read Glob Grep Edit Write Bash(git *) Bash(gh issue view *) Bash(npm run verify)"
tools+=" Bash(python3 .claude/hooks/anatoliy-delivery-pack/scripts/check_tests_unchanged.py $n)"
tools+=" Bash(npm run evidence -- tests/evidence/issue-$n.spec.ts)"
tools+=" Bash(python3 .claude/skills/deliver-item/scripts/check_run.py $n)"
tools+=" Bash(python3 .claude/skills/deliver-item/scripts/timing.py $n)"

# Match the two video review templates in /deliver-item.
video="ffmpeg -nostdin -n -abort_on empty_output -protocol_whitelist file -i .verification/issue-$n/video/*.webm"
tools+=" Bash($video -v error -vf fps=1:round=up,scale=-2:360,tile=3x4 -fps_mode passthrough test-results/issue-$n-*-sheet-%02d.jpg)"
tools+=" Bash($video -hide_banner -nostats -vf trim=start=*,trim=end_frame=1,showinfo -update 1 test-results/issue-$n-*.png)"

status=0
echo "Running /deliver-item $n headless..."
claude -p "/deliver-item $n" --output-format json \
  --max-turns 80 --max-budget-usd 5 \
  --permission-mode acceptEdits --allowedTools "$tools" > "$tmp" || status=$?

if [[ ! -s $tmp ]]; then
  rm -f "$tmp"
  stop_run "Claude produced no output. Check the CLI and sign-in."
fi
mkdir -p "$(dirname "$out")"
mv "$tmp" "$out"

# A run can report success even when a required command was refused.
python3 - "$out" <<'PY'
import json
import sys
from pathlib import Path

with open(sys.argv[1], encoding="utf-8") as file:
    try:
        run = json.load(file)
    except ValueError as error:
        sys.exit(f"Invalid JSON in {file.name}: {error}")
if not isinstance(run, dict):
    sys.exit(f"Expected a JSON object in {sys.argv[1]}")

usage = run.get("usage") or {}
print(f"Session: {run.get('session_id')} | error: {run.get('is_error')}")
print(f"Time: {run.get('duration_ms')} ms | turns: {run.get('num_turns')} | "
      f"output tokens: {usage.get('output_tokens')} | cost (USD): {run.get('total_cost_usd')}")

# Preserve the original JSON locally if Claude included a machine-specific path.
text = json.dumps(run, ensure_ascii=False).replace("\\\\", "/")
if any(p.as_posix() in text for p in (Path.cwd(), Path.home()) if p != p.parent):
    sys.exit("Local path in run.json. Left the original uncommitted for private review.")

print(run.get("result", ""))
for denial in run.get("permission_denials") or []:
    args = denial.get("tool_input") or {}
    print(f"Refused {denial.get('tool_name')}: {args.get('command') or json.dumps(args)}")
PY

if [[ $(git branch --show-current) == "$branch" ]]; then
  git add -- "$out"
  git commit --only -q -m "Add run.json from the headless run of #$n" -- "$out"
  echo "Committed $out on $branch."
else
  echo "The run ended outside $branch. Left $out uncommitted." >&2
  if [[ $status == 0 ]]; then status=1; fi
fi
exit "$status"
