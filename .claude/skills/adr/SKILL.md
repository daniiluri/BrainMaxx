---
description: Draft a decision record in docs/decisions from a choice the user made.
argument-hint: [decision, e.g. "JWT vs session cookies"]
disable-model-invocation: true
---
Existing records:
!`ls docs/decisions 2>/dev/null || true`

Write docs/decisions/NNNN-<kebab-title>.md for: $ARGUMENTS (NNNN = next number, start at 0001).
First ask me, one question at a time: which options I considered, what I chose, and why. Use only my reasons; if a reason is weak, say so instead of inventing a better one.
Sections: Context, Options, Decision, Consequences (good and bad).
