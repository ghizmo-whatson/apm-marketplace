---
name: grill-spec
description: Use /grill-spec to clarify a GitHub issue with its author and update it only with approval.
argument-hint: <issue-number>
---

# /grill-spec

Issue to review: `$ARGUMENTS`

## 1. Check the whole spec before asking

- If the argument isn't a single issue number, ask for one and stop.
- Run `gh issue view <number> --json title,body,url`. If any `gh` command fails, report it and stop.
- Compare the issue with `AGENTS.md` and the code. Check names, existing behaviour, conflicts and what the project can prove. Don't plan the build or edit files.
- Read the existing tests for the behaviour in the issue. Recheck them when proposing a change. If an expectation conflicts, explain which test would fail and ask how to resolve it before changing the spec.

Work through all five areas. Include examples, edge cases and constraints outside the numbered criteria. Keep a checklist in this session. Track each point separately as clear, irrelevant, open for delivery or needing a question. Mark it clear only if the spec, project rules or user answers settle it.

- **Output.** Which parts of an example are literal? Check wording, symbols, units, rounding and example values.
- **States.** Check empty, one, several and all items. What happens before and after each action, including confirmation, cancellation and failure?
- **Persistence.** What survives a reload, what resets and what should always reflect the current data? Could an old value reappear?
- **Usability.** What would count as readable or usable on the smallest supported screen? Check clipping, scrolling, keyboard access and what should be announced.
- **Proof.** For each Given/When/Then, could a broken feature pass? Check the starting state and expected result. If an action should change something, find an example where a stale result would visibly fail.

## 2. Ask one question at a time

- Reserve exactly one genuine, unanswered `[NEEDS CLARIFICATION]` for delivery. If it's missing, already answered or there are several, ask which decision to leave open.
- Pick the most important remaining gap. Explain what could go wrong, propose a concrete outcome or revised criterion in user terms and ask if it matches the user's intent. **End your turn and wait.**
- If an answer could refer to more than one proposal, ask which one the user meant before applying it.
- Record each question, answer and any change. Update the checklist and revisit affected requirements. Skip settled points. Continue until no questions remain apart from the reserved one.

## 3. Check the draft before showing it

- Keep the original structure. Trace every change, including exclusions, to an explicit user answer. Describe user behaviour in plain language. Leave out implementation details. Put exclusions under **Out of scope**.
- Where a check could pass despite a bug, add an agreed proof note stating what must be observable. Leave the evidence type to the delivery pack.
- Check the scope of each rule and proof note. Compare the states before and after each action. Look for transitions the criteria miss and cases where the result should stay the same.
- Independently verify every concrete example in the final draft, including your own. Replay the actions in order using the project's actual behaviour and data. Recalculate expected values and check that identical states give consistent results across criteria. If they disagree, propose a correction in step 2.
- Repeat the full checklist against the draft. Check that every answer is reflected and every requirement has a verifiable outcome. Try each possible answer to the open question. Does any example, criterion or proof note silently rule one out? If you find a gap, return to step 2.

## 4. Review and update

- Draft one comment grouped by section. For each change use `Question in plain words? → What changed`. Avoid chat references like Q1. List questions that changed nothing at the end.
- Show the issue URL, full revised spec and comment. Ask to publish both and add `grilled`. **Stop until the user says yes.**
- Send the approved spec to `gh issue edit <number> --body-file -`.
- Run `gh label create grilled --force`, then `gh issue edit <number> --add-label grilled`.
- Post the approved comment with `gh issue comment <number> --body-file -`.
