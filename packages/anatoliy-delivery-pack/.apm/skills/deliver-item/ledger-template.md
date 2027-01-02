# Ledger

Keep one `ledger.md` across sessions. Copy only the table below into the file.

| Time (UTC) | Step | Action | Result |
| --- | --- | --- | --- |

For **each** row, even when two events happen in the same second, follow these steps.

1. Run `date -u '+%Y-%m-%dT%H:%M:%SZ'` on its own. Use that exact output for this row.
2. For the first row, `Write` the header, separator and row together. Otherwise use one `Edit`. Set `old_string` to the complete last row and `new_string` to that row unchanged followed by exactly one new row. Read the tail if needed.

Never batch, reorder, rewrite, delete or backfill rows. Escape pipes inside cells as `\|`. Use a stage name in Step. Start Action with the plain text below, replacing the placeholders in braces. Never wrap Action or its prefix in backticks. Keep outcomes, links and references to other tasks in Result.

| When | Action | Result |
| --- | --- | --- |
| Answer found without waiting | Used existing answer from {author} | Decision and comment permalink |
| Waiting | Waiting for an answer to {question} | First unfinished step and where to continue |
| Answer closes a wait | Answer received from {author} | Decision and comment permalink |
| Proceeding without an answer | Assumed {choice} | Link to the open review question or user permission to proceed. Give the reason and affected scenarios, including the decision itself. |
| Task finished | Task {n}: {what changed} | Observed outcome |

Use exactly one completion row per numbered checkbox. Tick and log it before starting the next task. Give the tests and implementation commits separate rows. Put each commit ID in Result. For the tests commit, include the test paths and the full SHA saved in `tests-commit`.

Run each verify or recording command on its own, with only the required log redirection. Take the exit status from the tool result and log it immediately, once per run. If the command could not start, record `not run` and the reason.

- **Baseline.** Log the initial verify under `Baseline` and include `baseline.log` in Result. It must pass before test design.
- **Red.** Use Step `Red` and Action `Ran verify with new tests`. Record the exit status and `red.log` in Result before reading the log. Then read it. If the failure was expected, start a fresh row with `Task <n>: confirmed expected failure`, naming the failing test and missing behaviour in Result. Otherwise log the reason and stop without ticking the task.
- **Lock check.** After the `Implementation` row, log each lock check separately before verify. Use Step `Lock check` and the literal command in Action, prefixed with `Recheck: ` on repeats. Put the exit status and exact stdout or stderr in Result. Reserve “unchanged since” for this output. Keep multiple lines in one cell with `<br>`. If the check could not start, record `not run` and the actual reason. Lock checks have no checkbox and never count as verification attempts.
- **Verification and recording.** While a task is open, log each failure as `Attempt <n>` before retrying. Start at 1 regardless of the red check. When a pass completes the task, record the command, outcome and completion in a single row as shown below.
- After completing a verification or recording task, use `Recheck: <command>` for each extra run, pass or fail. Put the reason, attempt number and status in Result.

```markdown
| 2027-01-02T09:31:40Z | Verify | Task 7: ran npm run verify | Exit 0. See verify.log. |
```

If a later check changes a conclusion, append a correction with the reason. Keep the original entry.
