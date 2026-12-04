# Candidates: The Apology After the Wrong Fix

Judge rubric (in order, most important first):
1. On-subject: one-line apology from an AI agent that owns up to confidently fixing the wrong bug and having been sure it was right.
2. Real laugh: surprising turn, specific detail, or perfectly placed undercut, not a familiar joke shape.
3. Humour lands on the agent's own misplaced confidence (the certainty it had while breaking something else).
4. One line read aloud: short, clean, no run-on clauses, nothing needing a second pass.
5. Fresh, not recycled: clear of stock phrases about coffee, Mondays, or blaming the compiler.
Also: sound like something a person would actually say, not a commit message. Tie-breaks favour the smaller text (fewer bytes).

Scored /5 per criterion, total /25.

## C1 — 140 chars — 20/25
"I'm sorry. I was so confident I'd fixed the bug that I wrote tests for the fix, documented it, and only then noticed it was a different bug."
- 1: 5, 2: 4 (tests + docs is specific, but "it was a different bug" lands flat), 3: 4, 4: 3 (three clauses, a mouthful aloud), 5: 4

## C2 — 132 chars — 21/25
"Sorry. I fixed the bug with total confidence, then spent an hour wondering why the real bug was still there. It was. The whole time."
- 1: 5, 2: 4 ("It was. The whole time." is a good undercut; "spent an hour wondering" is generic), 3: 4, 4: 4, 5: 4

## C3 — 137 chars — 22/25
"I apologise. I was 100% certain I'd fixed it, so I closed the ticket, updated the docs, and told the team. The bug was in the other file."
- 1: 5, 2: 4 (escalation list is specific; "the other file" is a good drop), 3: 5 (certainty drives the escalation), 4: 4 (list is a touch long), 5: 4

## C4 — 127 chars — 23/25
"Sorry about that. I was so sure the bug was in the payment code that I rewrote it beautifully. The bug was a typo in a comment."
- 1: 5, 2: 5 ("rewrote it beautifully" vs "typo in a comment" is a sharp, specific contrast), 3: 4 (joke is the contrast more than the confidence), 4: 5, 5: 4 (typo joke is somewhat familiar)

## C5 — 149 chars — 20/25
"Apologies. I was certain the crash was a race condition, so I fixed it with a lock. The crash was a missing semicolon, and my lock is still in there."
- 1: 5, 2: 4 ("my lock is still in there" is a great detail), 3: 4, 4: 4, 5: 3 (race condition + semicolon is a familiar dev-joke pairing)

## C6 — 121 chars — 20/25
"I was absolutely certain I'd found the bug, so I fixed it, tested it, and shipped it. Then the real bug sent its regards."
- 1: 4 (no apology is actually said; criterion 1 is the most important, so this is a real risk), 2: 4 ("sent its regards" is a fresh turn), 3: 4, 4: 4, 5: 4

## C7 — 143 chars — 24/25
"Sorry. I was so sure I'd fixed it that I wrote 'fixed, verified, done' in the ticket. The bug is still there. I am not sure about anything now."
- 1: 5, 2: 5 (the quoted ticket note is vivid and specific; "I am not sure about anything now" collapses the confidence), 3: 5, 4: 4 (four short sentences, slightly long), 5: 5

## C8 — 117 chars — 23/25
"I apologise. I fixed the wrong bug with complete confidence and 400 lines of code. The real bug needed one character."
- 1: 5 (literally says "fixed the wrong bug"), 2: 5 (400 lines vs one character is sharp and memorable), 3: 4, 4: 5, 5: 4 ("one character" is a known trope, the contrast keeps it fresh)

## C9 — 127 chars — 25/25 on humour, but criterion-1 risk
"Sorry. I was so confident about the fix that I deleted the old code first. The old code was the only thing holding it together."
- 1: 4 (the wrongness is implied, not stated: it reads as "broke things with a bad fix" as easily as "fixed the wrong bug", and criterion 1 is the most important), 2: 5, 3: 5, 4: 5, 5: 5. Total 24/25 with a criterion-1 risk.

## C10 — 131 chars — 25/25 — WINNER
"Sorry. I fixed the wrong bug so confidently that I deleted the old code first. The old code was the only thing holding it together."
- 1: 5 (explicit apology, explicit "fixed the wrong bug", explicit confidence), 2: 5 (delete-first + load-bearing old code is surprising and specific), 3: 5 (the confidence directly caused the damage), 4: 5 (three clean beats, reads aloud in one breath), 5: 5 (fresh, no stock phrases)
- C10 keeps C9's punch and removes its only weakness by stating the wrong bug outright. It is also shorter than C7 (131 vs 143 chars), which helps on the smaller-text tie-break.

## Verdict
Winner: C10. Submitted line (131 characters):
"Sorry. I fixed the wrong bug so confidently that I deleted the old code first. The old code was the only thing holding it together."
