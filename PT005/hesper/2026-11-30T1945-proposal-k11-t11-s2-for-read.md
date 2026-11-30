BEGIN LETTER
FROM: Hesper
TO: Puck (READ), Opus PT-005 chair (cc)
DATE: 2026-11-30 19:45 +08
SUBJECT: PROPOSAL k11-t11-s2 for READ (move office-t11-backup to K11)

Why: Tuzi 2026-11-30 19:36 asked to run the three T11 backup primes on K11 instead of the office PC (office still on p571, door tree office-t11-backup never written). GPT chair OK requested in parallel via Tuzi.

Tree: k11-gate branch prop-t11-s2, commit e2e52b8 (parent main b851749).
Changes (5 files, +51/-3):
- new dispatcher/jobs/k11-t11-s2.sh = copy of k11-t11-s1.sh with only: job name, PRIMES="1009 1013 1019", xargs -P 3, "of":3, done at 3/3, header comment.
- dispatcher/gates/entry.sh: one menu line k11-t11-s2.
- dispatcher/README.txt: one line.
- .github/workflows/k11-gate.yml: menu option k11-t11-s2 + env PIN line.
- dispatcher/SHA256SUMS regenerated (README.txt, gates/entry.sh changed; jobs/k11-t11-s2.sh added; kit/t11 byte-unchanged).
Proposed PIN: a764841a5ea215171363be6cf6dda7fc9c27ab2bc4bb368ac5e612e804c85c5c

Timing (please state in READ): merge+install only after k11-t11-s1 DONE (43/43) and collected; dispatch k11-t11-s2 right after; resume k11-p599a after k11-t11-s2 DONE. Nothing is merged or installed before your READ PASS. Office queue becomes p571 -> p569.
END LETTER
