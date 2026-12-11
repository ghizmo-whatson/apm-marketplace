# Notes: `<github-user>-delivery-pack`

<!-- Your notes: one section per week 1 block. It comes with the basic pack, so your copy has it too. It isn't published with your pack. -->

## A. The basic pack's run

Tokens (`/usage`): · Time: · Times I stepped in:

- What did it read? *(the tool calls in the session)* 
- - It read the issue, the project notes and most of the app code and tests it was changing.
- What did it decide without asking? *(the diff, next to the spec)*
- - It hid the emojis from screen readers, slipped in an invisible space so "Postcard copied." could repeat, picked where the postcard goes and how it looks, and left focus where it was when the card opens.
- Where did it guess? *(its messages, and the `[NEEDS CLARIFICATION]` item)*
- - It guessed what to do about the emojis, whether that invisible space really makes a screen reader speak again, and whether the card looks fine on a narrow phone.
- Where would I have stepped in?
- - Clarification and not screenshots missing
- What did its own list of decisions leave out?
- - Pretty much everything but the emojis and the missing screenshots, and it also wrongly said that removing the last stop was covered by the same logic as reset.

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

Tokens: 7.3K · Time: 1m 47s · Times I stepped in: 0

- What did the basic pack add, and what did it cost?
- - Written report, extra browser tests, but costed 5% tokens overall

## D. Change log

| Version | What I changed | What I expected | What happened |
| --- | --- | --- | --- |
| 0.1.0 | Added point bullet that tells Claude to summarize the story in 1 sentence | To see the summary first | It generated the summary |
| 0.1.1 | Added bullet to ask the system to check for all [NEEDS CLARIFICATION] blocks | Questinare | System asked me on points in the issue |
| 0.1.2 | Added bullet to write plan and tasks file before generating the code | Plan related files generated | Files generated |

## E. Run it twice

- What differed between the two plans, and what rule would stop it?
- - The runs split the code into different files, built the postcard and the repeat "copied" message differently, tested the keyboard in different ways, and laid out their plans differently. Use one plan template that names every new file, function and test type, and give each new UI block its own file.
