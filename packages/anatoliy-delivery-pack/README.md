# anatoliy-delivery-pack

Two Claude Code skills for reviewing and delivering a GitHub issue.

- [`/grill-spec <issue-number>`](.apm/skills/grill-spec/SKILL.md) checks the spec against the code and tests, asks one question at a time and proposes an update. It asks for approval before editing the issue, adding the label and posting the review.
- [`/deliver-item <issue-number>`](.apm/skills/deliver-item/SKILL.md) creates a branch, resolves open questions, plans the work and tests the change. It commits code and tests first, then the evidence in `.verification/issue-<number>/`. It checks both commits and drafts a Reflection for approval. Pushing and opening a PR require separate permission.

## Install locally

With the two repositories side by side, run this from `island-hopper`.

```sh
apm install ../apm-marketplace/packages/anatoliy-delivery-pack --target claude
```

Start a fresh Claude Code session. To resume a waiting run, leave the branch and its files intact and repeat `/deliver-item` with the same issue number. The skill looks for an answer posted since the wait began. It can proceed on an assumption only if you explicitly ask.

## Requirements and limits

Use APM, Claude Code, Git, an authenticated `gh` CLI and the project's `AGENTS.md` toolchain. Island Hopper uses Node.js, npm and Playwright with Chromium. The two helpers need Python 3.8+ and use only the standard library.

- [check_run.py](.apm/skills/deliver-item/scripts/check_run.py) checks the [report](.apm/skills/deliver-item/report-template.md), task list and [ledger](.apm/skills/deliver-item/ledger-template.md) before the evidence commit. It checks local video links and time labels in passing runtime rows. Review the actual frames at each required size and decide which outcomes depend on an assumption.
- [timing.py](.apm/skills/deliver-item/scripts/timing.py) measures time from the first ledger entry to the evidence commit and separates recorded waits. It excludes any work outside that interval. Get token counts from Claude Code's `/usage`.
