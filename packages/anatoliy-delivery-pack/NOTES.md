# Notes: `anatoliy-delivery-pack`

<!-- Your notes: one section per block for weeks 1 and 2, and one for week 3's bottle. It comes with the basic pack, so your copy has it too. It isn't published with your pack. -->

## A. The basic pack's run

Tokens (`/usage`): 11,398 output (Sonnet 5.5, 16 input tokens, 567,415 tokens read from cache, 41,596 written to cache) · Time: 1m 36s · Times I stepped in: 0

- What did it read? *(the tool calls in the session)*
  - It read the issue, the project notes and most of the app code and tests it was changing.
- What did it decide without asking? *(the diff, next to the spec)*
  - It hid the emojis from screen readers, slipped in an invisible space so "Postcard copied." could repeat, picked where the postcard goes and how it looks, and left focus where it was when the card opens.
- Where did it guess? *(its messages, and the `[NEEDS CLARIFICATION]` item)*
  - It guessed what to do about the emojis, whether that invisible space really makes a screen reader speak again, and whether the card looks fine on a narrow phone.
- Where would I have stepped in?
  - Clarification and not screenshots missing
- What did its own list of decisions leave out?
  - Pretty much everything but the emojis and the missing screenshots, and it also wrongly said that removing the last stop was covered by the same logic as reset.

## B. Audit

| Criterion marked `Met` | Does its test check what the criterion says? | What I broke, and did a test fail? |
| --- | --- | --- |
| 1. Button only with stops | Yes, both the empty and one-stop cases. | Broke: showed the button on an empty trip; required two stops.<br>Tests: failed both times.<br>Verdict: Caught |
| 2. Exact postcard, line by line | The text, yes. The lines on screen, no. | Broke: wrote "1 stops"; ran the lines together on screen.<br>Tests: failed on the wording only.<br>Verdict: Partly caught |
| 3. Updates, closes when empty | No for removing the last stop. It only empties the trip with Reset. | Broke: froze the postcard; kept it open after removing the last stop.<br>Tests: failed on the frozen postcard only.<br>Verdict: Partly caught |
| 4. Copy and status messages | The words, yes. Not that the failure message is a status message. | Broke: said "copied" after a failed copy; moved the failure message out of the status area. I never broke the copied text.<br>Tests: failed on the wrong message only.<br>Verdict: Partly caught |
| 5. Closed after reload | Yes, in the browser test. The component test never reloads. | Broke: kept the postcard open after reload.<br>Tests: the browser test failed for the right reason.<br>Verdict: Caught |
| 6. Keyboard, 320 px, names, heading | No for keyboard reach. It jumps to the button instead of tabbing there. | Broke: clipped long routes; removed the heading; blocked Tab to the button. I also hid the focus outline, which this criterion doesn't ask about.<br>Tests: missed the blocked Tab.<br>Verdict: Partly caught |
| 7. All tests and `verify` pass | Only that they pass, not that the new tests are enough. Rows 2, 3, 4 and 6 show gaps. | Broke: nothing separate.<br>Tests: `verify` passed on the unchanged code.<br>Verdict: Not tested |

## C. Plain prompt

Tokens: 7,333 output (Sonnet 5.5, 22 input tokens, 797,080 tokens read from cache, 34,973 written to cache) · Time: 1m 47s · Times I stepped in: 0

- What did the basic pack add, and what did it cost?
  - The basic pack added a report, a verify log and two browser tests. It used 4,065 more output tokens (about 55%) and finished 11 seconds sooner. Including input and cache reads and writes, the basic pack used 620,425 tokens versus 839,408 for the plain prompt.
  - I recovered the Week 1 figures from Claude Code's local logs. I counted each request once, from the first prompt through the delivery reply. This excludes follow-up questions and branch management.

## D. Change log

| Version | What I changed | What I expected | What happened |
| --- | --- | --- | --- |
| 0.1.0 | Added point bullet that tells Claude to summarize the story in 1 sentence | To see the summary first | It generated the summary |
| 0.1.1 | Added bullet to ask the system to check for all [NEEDS CLARIFICATION] blocks | Questinare | System asked me on points in the issue |
| 0.1.2 | Added bullet to write plan and tasks file before generating the code | Plan related files generated | Files generated |
| 0.2.0 | Added `/grill-spec` | Catch gaps in Trip Distance and leave one open question | Asked five questions, clarified the 320 px check and left the one-stop case open. Missed a gap in AC4. |
| 0.2.1 | Updated `/grill-spec` after the first run | Catch weak examples, keep implementation details out of the spec and make the comment readable without the chat | Caught AC4 first and clarified reset. The comment made sense on its own, but the draft still mentioned `role="status"` and left “readable” vague. |
| 0.2.2 | Added a checklist before questions and a second pass over the draft | Catch gaps across the whole spec and propose fixes without prompting. Keep the delivery question open. | Six questions covered all five areas. Claude left the one-stop case open but missed a conflict with an existing browser test. |
| 0.2.3 | Check existing tests, the scope of each rule and the answer behind each edit | Flag conflicts, catch missed transitions and clarify ambiguous answers before editing | Claude spotted the browser test conflict, but AC3 and AC7 gave different totals for the same route. |
| 0.2.4 | Recheck every example in the final draft, including Claude's own | Catch inconsistent results by replaying the actions with project data | Claude caught its own error in AC5 and corrected `~182 km` to `~210 km` before I approved the update to #11. |
| 0.2.5 | Check the branch first, keep a live UTC ledger, tick tasks as they finish and review each criterion against its evidence | See the wait, failures and retries as they happen. Flag incomplete checks as `Not verified`. | The ledger showed my answer and a failed command. Claude logged the last three stages together. It marked AC8 `Not verified` but missed a wrong starting order in AC4. |
| 0.2.6 | Log each task and attempt separately | See the verify result before recording starts | Verify was logged at 10:53:13 UTC. Recording started five seconds later. The last two entries lacked task numbers. |
| 0.2.6 | Rebuild the starting state for each alternative | Both removal tests start from the original trip | Both started at `~142 km` and the walkthrough checked the remaining stops in order. |
| 0.2.6 | Put run details at the top of the report | See the issue link, installed pack name, version and date | All four were there. The version matched the lockfile. |
| 0.2.6 | Split the commits | Code, tests and walkthrough first, evidence second | `bee637e` held the implementation and walkthrough. Only evidence went into `107acd5`. |
| 0.2.6 | Check both commits and the files in Git | Hear which required files are missing, even if they exist locally | Claude reported nothing missing. I checked the committed tree and found all the files. |
| 0.2.6 | Draft a Reflection and ask before posting | Review the draft in chat and decline publication | Claude asked first. The draft claimed 15 minutes and referred to a table outside the draft. |
| 0.2.7 | Calculate elapsed time from the ledger and evidence commit | See the total and the time spent waiting separately | 6:05 elapsed, 3:17 waiting, 2:48 excluding the wait. I checked the timestamps. |
| 0.2.7 | Make the Reflection readable on its own | Each criterion has a result and evidence, including gaps | It included the issue link but grouped all eight criteria under one claim. |
| 0.2.7 | Check each part of a requirement | A passing build alone cannot prove offline behaviour | Claude cited local data for offline use but didn't test it. AC8 went back to `Met` despite the gap in the report. |
| 0.2.7 | Stop at a blocking question | Leave a single open wait on the branch without posting anything | One wait was recorded before the baseline. I posted the question myself. |
| 0.2.7 | Allow an assumption only when I ask | Only dependent `Met` rows say `assumption-bound` in Evidence | My reply was treated as confirmed. I'll try the assumption path in Run 4. |
| 0.2.7 | Resume from the ledger and issue comments | Pick up my reply in a new session and cite it in the ledger and report | The second session found my answer and cited it in the ledger, plan and report. |
| 0.2.8 | Compare each `Met` with the gaps before committing | An unobserved outcome stays `Not verified` | AC8 and offline use both got `Not verified`. |
| 0.2.8 | Check the report, ledger and checklist with a script | Catch invalid results, evidence types, grouped tasks and open boxes | The check passed before commit 2. All nine boxes were ticked. It missed four completion rows without a task number in Action. |
| 0.2.8 | Give each clarification its own decision row | Only results that depend on my agent's assumption carry the label | Only D1 was tagged, correctly. The ledger also listed AC1, AC4 and AC7, which don't depend on D1. |
| 0.2.8 | Put the results table inside the Reflection | Read every result and its evidence without the chat | I couldn't check the chat-only draft from the committed files. |
| 0.2.9 | Match each checked task to one completion in Action | Flag missing, repeated and grouped entries without changing history | The script flagged tasks 6–9 in Run 4. In Run 5 all eight tasks had a row. It couldn't tell that Claude ticked two at once. |
| 0.2.9 | Try the alternative before recording an assumption and compare the ledger, plan and report | Only list scenarios whose expected result would change | All three files agreed on the one-stop case, adding the first stop and removing one of two stops. |
| 0.2.9 | Check runtime conditions directly, including offline use | See a test under the stated condition or an explicit gap | Claude still only checked the code for network calls. It marked offline use and screen-reader speech `Not verified`. |
| 0.2.9 | Move the report and ledger formats into two templates | Keep the same evidence and timing with a shorter skill | The report kept all four run details and 14 typed rows. The timer read the new ledger correctly. The report still lacked links to individual videos. |
| 0.2.10 | Record each visible outcome using the project's walkthrough and verify the final source | See the walkthrough in commit 1 and a passing log for that code | The walkthrough went into `7acf148`. Verify passed again after Claude wrote it. |
| 0.2.10 | Review the screenshots and videos separately at each size | Catch a cropped result or a stale caption before calling it verified | Claude sampled full frames every 6 s, then caption strips every 2 s. It filled gaps with screenshots. |
| 0.2.10 | Link each visible result to its test, screenshots and timed video evidence | Find the exact moment without guessing filenames. Explain any missing test. | All 30 PNG links worked. Both videos were linked above the table and several times pointed to the previous state. |
| 0.2.10 | Exercise offline use in a test at the point the spec requires | See what still works with networking disabled | The browser test disconnected after loading, built the trip and checked the change from 142 to 97 km. |
| 0.2.10 | Read both commit IDs and count recorded files from Git | Match the committed files at each size | Both IDs were correct. Git had 15 screenshots and one video per size. |
| 0.2.10 | Compare the Reflection with every report row and count interventions by reason | Keep every result and explain when I stepped in | All 14 results and my one answer were there. The offline row lost the “after loading” qualification. |
| 0.2.11 | Check each caption and result together in the full video frame | Catch any missed state at either size | All 19 moments matched at both sizes. Claude spotted that the third stop was below the frame after reload at 320 px. |
| 0.2.11 | Reopen each clip at the cited time and check the links in each row | Find the right frame directly from the report | All 42 video references and 42 PNG links worked. I checked all 38 distinct video frames. |
| 0.2.11 | Keep the task number for commit 1 and log every verify separately | See every attempt and one completion per task | Task 10 was fixed. Tasks 5 and 8 had duplicate rows. The checker flagged task 7 because its Action also mentioned task 6. |
| 0.2.11 | Check counts against the run and carry limits into the Reflection | Keep the summary as precise as the evidence | All 13 results matched. The draft kept the offline, mobile and screen-reader limits. Claude corrected the pass count in a new ledger row. |

## E. Run it twice

- What differed between the two plans, and what rule would stop it?
  - The runs split the code into different files, built the postcard and the repeat "copied" message differently, tested the keyboard in different ways, and laid out their plans differently. Use one plan template that names every new file, function and test type, and give each new UI block its own file.

## 2A. My spec

- Spec: [Route distance (#11)](https://github.com/ghizmo-whatson/island-hopper/issues/11)
- The grill's best question, and what it changed:
  - The best question in the first run was what “readable at 320 px” meant. We agreed the full `~N km` text had to fit without clipping or horizontal scrolling.
- What I fixed in `/grill-spec` after the first try:
  - The first draft mentioned `localStorage` and `role="status"`. The comment referred to questions by number. I changed the skill to stick to user behaviour, check each criterion for false positives and include the actual questions in the comment.
  - The second run covered reset and cancellation but skipped the exact format, persistence and the 320 px check from the first run. The reset wording also assumed a visible result for a single stop, which was still open. In 0.2.2 I added a second pass to catch these conflicts before approval.
  - On the third run Claude asked which trip would prove that reload works. We chose to reorder the stops first, then reload. Restoring the original order would show `~142 km` instead of `~97 km`.
  - I agreed to announce the distance in the status message. We caught a conflict during review. `tests/e2e/journey.spec.ts` expects the exact old message after a move. AC7 also missed adding the second stop if the first one shows no distance.
  - The draft said every check needed a different number, even though reload and cancel should keep the same total. It also put saving the distance out of scope after Claude suggested leaving that line out. My answer covered several proposals, so the skill should have asked which I meant.
  - On the fourth run Claude spotted the exact status message check in `tests/e2e/journey.spec.ts`. I chose to keep the messages unchanged and show the distance as ordinary text.
  - Claude checked the original examples but got its own example in AC7 wrong. Adding Paphos to Nicosia → Troodos puts it last. That gives the same route as AC3 and a total of `~97 km`. The draft and comment both said `~142 km`. I added a final check for every example in 0.2.4.
  - On the fifth run the check caught a mistake before I had to point it out. Troodos → Larnaca is 68.4 km. Adding Larnaca to Nicosia → Paphos → Troodos gives 210.487 km. I agreed to round only the final total, so AC5 now checks `~97 km` → `~142 km` → `~210 km` as stops are added.
  - I approved the revised spec and Claude updated #11. The spec keeps distance announcements separate from the existing status messages. We left one question for delivery about showing zero or hiding the distance for a single stop.
- The criterion that was hardest to make provable, and how I rewrote it:
  - AC4 was the hardest to prove. Removing Troodos from Nicosia → Troodos → Paphos still leaves `~97 km` after rounding. A stale total would pass. On the second run Claude spotted the gap and suggested removing Paphos from Nicosia → Paphos → Troodos. I agreed to the change from `~142 km` to `~51 km`.

## 2B. The gap

- What my week 1 run was missing, or had wrong, against the Required table:
  - `own-pack-run-1` had no ledger, screenshots or video. The report linked the issue but left out the pack name, version and date. Code and evidence went into one commit.
  - `verify.log` showed 50 unit/component tests and 7 browser tests passing. All seven criteria had typed rows, but AC6 was marked `Met` even though the keyboard test called `.focus()` directly. It never checked whether Tab could reach the buttons. The 320 px test checked layout without trying to copy.
- What my pack asked and guessed on its first run of my spec:
  - Control run with 0.2.4 on `week2-control` (`dd4aa1a`). Claude asked about one stop and waited. I answered “Hide it”. It chose a 6371 km Earth radius and a separate polite live region. It derived the distance from the trip on each render.
  - All 51 unit/component tests and 6 browser tests passed. AC4 was marked `Met`, but the test reordered the trip first and removed Paphos from the end. The spec asks for removal from the middle, going from `~142 km` to `~51 km`.
  - For AC8 the report said `Met (DOM level)`. The test checked the markup and status text. Nobody verified actual screen-reader speech. Contrast was left unverified and the run produced no screenshots or video.
  - A failed `sed` command on macOS left the first commit without a report and with every task unchecked. Claude added the report and ticked all tasks in one amend. I want the next run to record progress and failures as they happen.
  - Run 1 with 0.2.5 on `week2-run-1` (`0762f55`)
    - I answered “Hide it” again. The ledger was already there when Claude asked. It recorded the wait, my answer and the `sed` retry. All nine tasks were ticked, but tasks 2–6 shared two entries.
    - The verify log finished at 10:41:27 UTC and the last video at 10:41:32. Claude logged verify, recording and the report together at 10:41:50.
    - 59 unit/component tests and 6 browser tests passed. AC8 was `Not verified` because nobody tried a screen reader. AC4 still got a false `Met`. Removing Paphos worked this time, but adding it back put it last. Removing Nicosia then left Troodos → Paphos. The reverse order also gives `~46 km`.
    - The report still lacked the pack name, version and date. Code and evidence were in one commit.
  - Run 2 with 0.2.6 on `week2-run-2`
    - I answered “Hide it” in chat. All 58 unit/component tests and 7 browser tests passed. AC4 finally used the right starting order for both removals. AC6 checked the full order after reload and AC7 started at `~142 km`.
    - The draft said 15 minutes. From the first ledger entry at 10:51:06 UTC to the evidence commit at 10:53:56 it took 2 min 50 s, including 25 s waiting for my answer.
    - The draft overstated AC7 and AC8. Only the component tests split the reset cases. Watching the live region change doesn't tell me what a screen reader says. The report also marked offline use `Met` without testing it.
- What happened when it resumed in a new session, and anything it redid or lost:
  - Run 3 with 0.2.7 on `week2-run-3` (`a4d8f78`, `30f8ec4`)
    - I copied the question to #11, closed the first session and [answered on the issue](https://github.com/ghizmo-whatson/island-hopper/issues/11#issuecomment-7838665506). In a fresh session I just ran `/deliver-item 11` again.
    - Claude kept the branch and the original wait. It found my answer, recorded who replied and linked the comment. It didn't ask again. There was no plan yet, so it ran the baseline once and wrote the plan. The browser test checked that the distance first appeared at two stops.
    - All 64 unit/component tests and 15 browser tests passed. Tasks 3 and 4 shared a ledger row. The checklist still had an open task for checks after commit 2. The report marked AC8 `Met` even though no one ran a screen reader.
  - Run 4 with 0.2.8 on `week2-run-4` (`2eecde7`, `512db58`)
    - This time I told Claude to go ahead without an answer. It waited 35 seconds, then assumed a trip with one stop should hide the distance. It didn't reuse my reply from Run 3. The report should have said there was no new answer for this run. My earlier comment was still there.
    - Only the one-stop decision D1 needed `assumption-bound` in the report. Showing zero instead would leave the empty trip, both removals from three stops and the full reset unchanged. The ledger listed those cases too. The live region would change when going from two stops to one, but AC8 stayed `Not verified` because nobody tried a screen reader.
    - The run took 4:04 from the first ledger row to the evidence commit, 3:29 excluding the wait. All 60 unit/component and 14 browser tests passed. A separate review confirmed offline use after loading. Claude didn't run that check, so its report correctly left it unverified.
    - The script passed even though only tasks 1–5 had their own number in Action. Claude put 6, 8 and 9 in Step and mentioned 7 in Result. It also combined two failed attempts with their retries.
  - I checked the seven required rules before splitting the templates. The pack still asks before assuming or publishing, checks the original tests and both commits, and drafts a Reflection for approval.
  - Run 5 with 0.2.9 on `week2-run-5` (`1adc599`, `fd38703`)
    - Claude found my old reply and explained why it didn't count. I gave it permission to assume again. It chose to hide the distance until the second stop. Only the decision row needed `assumption-bound`. All three affected scenarios shared that one decision.
    - The run took 3:29, including 44 seconds waiting and 2:45 excluding the wait. All 54 unit/component and 7 browser tests passed. Claude wrote the walkthrough after running verify. A separate check on the final commit passed too.
    - The checklist passed even though Claude ticked off the recording review after looking at screenshots only. It also said 20 of 32 screenshots were committed. I checked the Git tree and found all 32 and all 12 videos.
    - I declined publication. The Reflection had its own table this time but left out the FR-1 to FR-4 row. It counted two interventions. I can only find one in the chat before the draft, when I allowed the assumption.
  - Run 6 with 0.2.10 on `week2-run-6` (`7acf148`, `f13fcc4`)
    - I answered “Hide until two stops” in chat. Claude recorded a confirmed decision. The run took 7:25, including 1:09 waiting and 6:16 working. Verify passed with 63 unit/component and 8 browser tests.
    - The report had 13 `Met` rows and one `Not verified`. The offline test ran after loading. AC8 stayed open because the tests checked live-region updates without running a screen reader.
    - The checker flagged task 10. Claude logged “Commit 1” without its task number and mentioned the last verify in the same row. The ledger listed 13 moments instead of 15. Both the ledger and report said 14 new component tests. The diff showed 13.
  - Run 7 with 0.2.11 (`6202d2a`, `294a606`)
    - Claude asked before using the owner's earlier comment. I confirmed it in chat. That was my only intervention. The run took 10:59 including 16 s waiting and 10:43 working. Verify passed with 66 unit/component and 12 browser tests.
    - The first browser run caught an incorrect expectation in a test. Paphos → Nicosia → Troodos gives 148 km. Claude fixed the test and logged the retry together with the failure. All 11 tasks were checked off. Four ledger warnings remained, with no blocking errors. The correction row kept the original count visible. The final count was 12 Met and AC8 Not verified.
    - The draft kept all 13 results and I declined publication. The local GitHub CLI (2.106.1) rejects `--comments` together with `--json`. Claude recovered with `gh issue view 11 --json comments`. Keep the fresh-answer check for Resume. An older reply needs explicit confirmation.

*(Add a change-log row in section D for each change.)*

## 2C. Runtime evidence

- The example video's length before my fix: **1.32 s on desktop** (33 frames) and **1.40 s at 320 px** (35 frames) · after: **9.68 s on desktop** and **9.72 s at 320 px**
  - I recorded the unchanged example on `island-hopper/main` at `f0f9cfe`. Both recordings used 25 fps.
  - At 0.28 s the desktop caption still said “Start: an empty trip” with two stops on the map. At 320 px the empty trip was below the screen. The final caption appeared for just one frame at 0.40 s. At 0.44 s the map came into view and the caption was gone. Both were visible in the screenshot.
  - I could follow all three clicks. At 320 px I saw the empty trip with its caption for 2 s, then the numbered map with the final caption for 3.76 s (94 frames).
- What I changed in the recorder:
  - I added 400 ms after clicks and key presses, held each highlight for half a second and raised the evidence test timeout to two minutes. The recorder scrolls to the target and holds each shot for 1.5 s, or 2–4 s with a caption. The old caption clears before the next action.
  - `npm run verify` passed on main with 39 unit and component tests and 4 browser tests.
- One thing my feature's video showed that the tests didn't, or the other way round:
  - Early observation from Run 1, before changing the recorder. Claude saved 26 screenshots and two videos of #11 (2.88 s desktop, 2.92 s mobile). The tests checked the right totals for AC5, but shots 10 and 11 still said AC4 and `~46 km` above `~97 km` and `~142 km`.
  - Run 2 fixed the AC5 captions and produced 30 screenshots and 16 clips (1.00–1.52 s each). In the 320 px AC1 clip, My Trip was off screen the whole time. A full-page screenshot can show something the video misses.
  - Run 3 saved 30 screenshots and two 3.72 s videos. The one-stop screenshot showed my decision. In the mobile video the panel was still off screen when that caption appeared.
  - Run 4 saved 32 screenshots and 18 clips. The 320 px screenshot showed Paphos as the only stop and no distance. The caption covered the page title.
  - Run 5 saved 32 screenshots and 12 clips (1.20–1.52 s each). The browser test checked the order and `~97 km` after reload. In the mobile video I could see the stops in order. The caption said `~97 km`, but I couldn't see the distance line. The full-page screenshot showed both.
  - I also replayed the Run 5 reset case at 320 px. The video showed the confirmation question and `~142 km` together. Cancelling kept the distance. After I confirmed the reset, the trip stayed empty through a reload.
  - Run 6 used the recorder from `4906b9e`. I checked 15 moments per size in two videos (76.24 s desktop, 76.16 s at 320 px). After reload I could finally see `~97 km` on mobile. The map showed the route, but the list extended below the frame. The browser test checked all three stops in order.
  - On the mobile video, the report put AC3 at 12–14 s. At 13 s I still saw `~142 km`. At 16.64 s I saw `~97 km`. For AC5, 63 s still showed `~142 km` and 66.32 s showed `~210 km`. The right moments were there, but I had to find them myself.
  - Run 7 split the walkthrough into eight clips per size (8.20–20.68 s each). All ten visible rows linked directly to the images and clips. In the 320 px reorder clip, 00:03 showed 142 km and 00:08 showed 97 km. In the add clip, 00:10 showed 210 km. The earlier timing problem was gone.
  - At 00:09 in the 320 px reload clip I could read 97 km and the first two stop names. The full PNG and browser test confirmed Paphos in third place. A few captions partly covered the panel heading without hiding the distance. The offline test covered use after loading. Real screen-reader speech was still unverified.

## 2D. Baseline and ship

Version: 0.2.11

| Tokens (`/usage`, both sessions) | Time | Times I stepped in |
| --- | --- | --- |
| Sonnet 5.5 · 102 input, ~41.1K output, ~5.72M cache read, ~152.3K cache write | 15m 16s elapsed, including 5m 04s waiting. 10m 12s excluding the wait. | 1 · I [confirmed on #11](https://github.com/ghizmo-whatson/island-hopper/issues/11#issuecomment-7841661511) that one stop shows no distance. |

- What did the proof cost, compared with `own-pack-run-1`? Is the gap bigger than the drift between your two week 1 runs?
  - The two sessions cost $0.17 and $1.42 ($1.59 total). The token counts add up to about 5.92M including cache reads and writes. Claude rounded the displayed counts.
  - The Week 1 logs show 15,025 output tokens for `own-pack-run-1` and 15,160 for `own-pack-run-2`, a gap of 135. Week 2 used 41,066 across both sessions, up 26,041 from the first run. That's well above the Week 1 gap. The feature also changed, so I can't attribute the full increase to the ledger, 28 screenshots and two videos.
  - I pushed [`issue-11`](https://github.com/ghizmo-whatson/island-hopper/tree/issue-11) with the implementation in `fd51ce2` and the evidence in `b1f591d`. All 59 unit and component tests and 11 browser tests passed. The [report](https://github.com/ghizmo-whatson/island-hopper/blob/issue-11/.verification/issue-11/report.md) has 19 rows marked `Met`. AC8 and FR-5 both stayed `Not verified` because nobody ran a screen reader. Claude published the Reflection after my approval.
- What I changed in my spec after the run, and why:
  - I clarified the one-stop case in the comments on [Issue #11](https://github.com/ghizmo-whatson/island-hopper/issues/11). There's no distance to travel until the second stop. After the run I added a proof note to AC8 asking the next person to check what the screen reader actually announces. My tests showed the text changing in the live region, which could still pass if the reader stayed silent.
  - The second session picked up my new comment and resumed at the plan. The first ledger entry missed the older replies. Claude kept it and added a correction.
