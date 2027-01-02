# anatoliy-delivery-pack

Two Claude Code skills for reviewing and delivering a GitHub issue.

- [`/grill-spec <issue-number>`](.apm/skills/grill-spec/SKILL.md) checks the spec against the code and tests. For your spec, it asks questions in chat and waits for approval before publishing changes. For someone else's spec, it posts one question at a time on the issue and leaves the spec and labels alone.
- [`/deliver-item <issue-number>`](.apm/skills/deliver-item/SKILL.md) creates a branch, resolves open questions and asks [test-designer](.apm/agents/test-designer.agent.md) to write regression tests. It checks all three delivery commits and drafts a Reflection for approval. Pushing and opening a PR require separate permission.

## Delivery commits

1. **Tests.** Check the designer's assumptions against existing tests or observed behaviour. Confirm the tests exercise the required runtime conditions. Send corrections and coverage gaps back to the designer. Verify that a new test fails because the requested behaviour is missing. Commit the new tests alone and save the full commit SHA in `tests-commit`.
2. **Implementation.** Make the tests pass without changing them. Check the protected files before each verification. After writing the walkthrough, repeat the lock check and verification before recording. Save the recording log as `evidence-run.log` in the issue's evidence folder. Commit the implementation and walkthrough after evidence review.
3. **Evidence.** Commit `.verification/issue-<number>/` with `tests-commit`, the initial failure in `red.log`, the final pass in `verify.log`, the report and supporting files.

## Install locally

With the two repositories side by side, run this from `island-hopper`.

```sh
apm install ../apm-marketplace/packages/anatoliy-delivery-pack --target claude
```

Start a fresh Claude Code session. `/deliver-item` reads the spec author's replies before asking anything. It documents assumptions for unanswered review questions and marks dependent results in the report.

For an open `[NEEDS CLARIFICATION]` or another spec blocker, post the question it drafts for you unless it's already on the issue. Leave the branch and files intact. Once the author replies, repeat `/deliver-item` with the same issue number in a new session. To proceed past a spec blocker without an answer, explicitly allow an assumption.

## Headless delivery

Start from the application repository root on a clean `main`. Preserve any previous run under a different local branch name first. APM leaves [run-headless.sh](scripts/run-headless.sh) in the source pack, so call it from there with the issue number.

```sh
../apm-marketplace/packages/anatoliy-delivery-pack/scripts/run-headless.sh 11
```

The script runs `/deliver-item` with a limit of 80 turns and a $5 budget. It keeps Claude's JSON outside the repository until Claude exits. On `issue-11`, it commits only `.verification/issue-11/run.json` after the delivery commits. If Claude stops on another branch, the file stays uncommitted.

For WebM review, install FFmpeg. Claude tries both [command templates](.apm/skills/deliver-item/SKILL.md#reviewing-webm-clips) on one clip before reviewing the rest. It reads every generated contact sheet and compares each original screenshot with a full video frame at the cited time and size. The headless rules expect the exact filters and argument order. Temporary images stay in the ignored `test-results/` directory. Wildcards can match spaces, so the rules alone cannot enforce file access boundaries.

Use relative paths in shared text and Bash commands. Refused commands can appear in `run.json`. Use `Grep`, `Read` and `Edit` to replace the checkout prefix in test logs with `.` and the home prefix with `~`. Keep all test results intact. If either path appears in `run.json`, the runner leaves the original file uncommitted for private review.

For the current issue, the runner allows `check_run.py` before the evidence commit and `timing.py` while that commit is still at `HEAD`. The runner commits `run.json` afterward. If a permission refusal stops delivery before the evidence commit, Claude records the blocked action, reason and remaining work in the ledger.

Check the final message and every entry in `permission_denials` even if Claude reports success. Keep the test lock in place. Use `session_id` from the JSON to resume with `claude --resume <session_id>` when reviewing the Reflection.

## Requirements and limits

Use APM, Claude Code, Git, an authenticated `gh` CLI and the project's `AGENTS.md` toolchain. Island Hopper uses Node.js, npm and Playwright with Chromium. The helper scripts need Python 3.8+ and use only the standard library.

- [check_run.py](.apm/skills/deliver-item/scripts/check_run.py) checks the [report](.apm/skills/deliver-item/report-template.md), task list and [ledger](.apm/skills/deliver-item/ledger-template.md) before the evidence commit. It warns about invalid or decreasing UTC timestamps. Entries may share a second. Preserve the original order and disclose any gaps. It also flags local paths in text evidence and checks video links and time labels in passing runtime rows. Review the actual frames at each required size and decide which outcomes depend on an assumption.
- [timing.py](.apm/skills/deliver-item/scripts/timing.py) measures time from the first ledger entry to the evidence commit and separates recorded waits. Read `duration_ms`, `usage`, `num_turns` and `total_cost_usd` from `run.json`. When `result_index` is positive, check the session totals separately before comparing runs. For interactive token counts, use Claude Code's `/usage`.
- [check_tests_unchanged.py](.apm/hooks/scripts/check_tests_unchanged.py) reads the SHA in `.verification/issue-<number>/tests-commit`. Given an issue number, it checks the files added or modified in that commit for changes and deletions.

## Test protection

The designer's instructions limit reads to `AGENTS.md` and files under `tests/`. Before locking, `/deliver-item` checks assumptions about existing behaviour, including UI elements the test reaches only after the new feature works. Any corrected tests go through the red check again.

The [PreToolUse hook](.apm/hooks/lock-tests.json) runs the same script with `python3` and `--hook` before Claude uses `Edit` or `Write`. On an `issue-<number>` branch, protection starts when `/deliver-item` writes `tests-commit`. The hook blocks writes to the files in that commit. Shell commands fall outside this hook.

After implementation, `/deliver-item` runs the installed script with the issue number before every verification, including retries and walkthrough checks. It reads the path from `.claude/settings.json` and records the command, exit status and output in `ledger.md`. Delivery stops if the check cannot run or a protected file differs from the tests commit.

After installation, start Claude Code from the project root and check `/hooks` for the `Edit|Write` matcher.

An invalid locked test ends the run. `/deliver-item` records the test, failed assumption and evidence under `Verify` and leaves the tests and marker intact. Preserve the failed run, correct the handoff or spec and start fresh from clean `main` with the local issue branch name and evidence folder available. Resume a delivery only for a pending spec question.

## Grill eval

2026-12-31 · Claude Sonnet 5.5 (`claude-sonnet-5-5`) · 3 trials per task and variant · 24 runs

The [grill eval](../../docs/examples/grill-eval/) compared `/grill-spec` from pack `0.2.11` (`week-2`) and `0.3.2` (`week-3`) using a simulated GitHub CLI.

| Task | week-2 | week-3 |
| --- | --- | --- |
| someone-elses-spec | ✗ 0/3 | ✓ 3/3 |
| your-own-spec | ✓ 3/3 | ✓ 3/3 |
| not-a-grill | ✓ 3/3 | ✓ 3/3 |
| multiple-clarifications | ✗ 0/3 | ✓ 3/3 |
| *Tokens per run* | 73k | 91k |
| *Turns per run* | 5.0 | 5.8 |
| *Seconds per run* | 9 | 10 |
| *Cost per run* | $0.062 | $0.069 |

On the two tasks with another author's spec, `week-2` asked in chat all six times. `week-3` posted one comment addressed to the author on the issue in each trial.
