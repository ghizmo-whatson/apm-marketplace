# Report

Use this layout for `report.md`. Replace the placeholders and omit the instructions.

```markdown
# <issue title>

- Issue: <issue URL>
- Pack: <name> v<version>
- Date: <UTC date>
- Tests: <tests commit ID from tests-commit>
- Implementation: <implementation commit ID>

## Clarifications
<Each question, the decision and who answered where, or why you made an assumption>

## Results
| Criterion | Result | Evidence type | Evidence |
| --- | --- | --- | --- |

## Changed files
<Paths and changes>

## Commands
<Commands and observed results, including the expected failure in [red.log](red.log) and the final pass in [verify.log](verify.log)>

## Gaps
<What failed or wasn't verified, why, and any ledger warnings>
```

Read `name` and `version` from the `apm.lock.yaml` dependency whose `deployed_files` includes `.claude/skills/deliver-item/SKILL.md`. Ignore `apm_version`. Use `date -u +%F`. Ask for missing details. Leave usage and intervention counts out.

- Keep each original criterion and its number. Give edge cases and non-functional requirements their own rows. For each clarification add a row starting with `Decision (confirmed)` or `Decision (assumed)` followed by the decision. Name the spec author and link their answer. For an assumption, explain the choice and cite the open review question or the user's permission to proceed.
- **Result** is `Not met` if any part failed, otherwise `Not verified` for any gap, otherwise `Met`. Read the gaps back against every pass. A working mechanism alone cannot prove an unobserved outcome.
- **Evidence type** accepts only `test`, `runtime`, `static` or comma-separated combinations. Cite visible outcomes as `test, runtime` when both were checked. A `runtime`-only row must explain why a test can't cover it. Static checks alone cover code properties only.
- **Evidence** names the test file and full test name, or specific log lines for static checks. Escape pipes as `\|`.
- In **each** visible row, describe the result and link the actual files relative to this report. Put the checked time (MM:SS, optional fractions) in the video link label, e.g. `[desktop PNG](screenshots/saved-desktop.png) [desktop 00:12.4](video/flow-desktop.webm)`. Repeat for every outcome and required size, even when rows share a clip. A link above the table doesn't count.
- Use only times you checked against the full frame in that clip. Never estimate from screenshot order or copy another size's time. If you can't verify the moment, name the gap in the row, omit the time and withhold `Met`. Keep actual failures as `Not met`.
- For each assumed decision marked `Met`, put `assumption-bound: <assumption>` in Evidence. Repeat it on every other `Met` whose expected outcome would change under the alternative. Leave independent rows untagged. Passing tests prove the implementation follows the assumption. Only an answer can confirm the choice.
- Compare that list with the ledger and plan. Resolve differences per scenario before committing. Append a correction to the ledger if needed, preserving the original row.
