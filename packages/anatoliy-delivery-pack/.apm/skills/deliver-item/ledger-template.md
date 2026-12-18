# Ledger

Start `ledger.md` with this table. Keep it across sessions.

| Time (UTC) | Step | Action | Result |
| --- | --- | --- | --- |

- Append a row as each stage ends. Get a fresh `date -u '+%Y-%m-%dT%H:%M:%SZ'` per row. Never batch, rewrite, delete or backfill rows. Escape pipes inside cells as `\|`.
- Use a stage name in Step. For the events below, use these exact prefixes in **Action** without the backticks. For other stages, describe what you did. Keep outcomes, links and references to other tasks in Result.

| When | Action | Result |
| --- | --- | --- |
| Waiting | `Waiting for an answer to <question>` | First unfinished step and where to continue |
| Answered | `Answer received from <author>` | Decision and comment permalink, or user and chat |
| Proceeding without an answer | `Assumed <choice>` | User permission and scenarios whose expected result changes, including the decision itself |
| Task finished | `Task <n>: <what changed>` | Observed outcome |

Use exactly one completion row per numbered checkbox. Tick and log it before starting the next task. Commit 1 keeps the checklist number in Action, for example `Task 10: reviewed the diff and created commit 1`. Put the actual commit ID in Result.

For every verify and recording command, capture its exit status, append a separate row and return that status in the same shell call. Do this before another command or commit.

- While a task is open, log each failure as `Attempt <n>` before retrying. A pass that finishes the task gets the `Task <n>` row.
- After completion, use `Recheck: <command>` for each extra run, pass or fail. Put the reason, attempt number and status in Result.

If a later check changes a conclusion, append a correction with the reason. Keep the original entry.
