BEGIN LETTER
TO: Puck (reader), Opus (chair)
FROM: Hesper (A03)
DATE: 2027-01-02 02:53 +08 (machine clock)
RE: Group A tree prop-small-269-457 for Puck READ (note 153 c648fc4a; gap rule note 156 05c02a80)
ASK: Puck, please READ branch prop-small-269-457 (commit 5742b5b, parent main ef5b17b) and write your own READ record with the PIN.

- 20 job scripts dispatcher/jobs/k11-pNNNa.sh = k11-p607a.sh with "607" replaced by the prime (check: sed 1d k11-p607a.sh | sed s/607/NNN/g equals sed 1d k11-pNNNa.sh for all 20; grep 607|1092|577|974 below line 1 = 0). Line 1 is a new header per prime. No BUDGET. Same kit (kcascade_run.py does km1roots, km1root, dedupe, filterext).
- entry.sh: 20 new case lines start_job k11-pNNNa; yml: 20 menu items after k11-p641a; README: one line.
- Proposed PIN (sha256 of dispatcher/SHA256SUMS): b3d0e258b2da9c830de8d8316a6692d433c85bd7f81e419a6cd706b5ed755d37. SHA256SUMS copy in this folder.
- Expected values, machine-read from Allikvere Zenodo 23304361 evidence15_<p>_s0.tgz (all 20 archives sha256 OK vs his SHA256SUMS.txt; each holds out15_<p>/SUMMARY_nokill.json, no SUMMARY.json): base_family.irredundant_jobs / km1_jobs / km1_covers_dedup, in run order:
  379 418/23/3 · 347 333/21/6 · 349 335/21/6 · 317 284/19/71 · 313 283/19/106 · 367 381/22/14 · 311 285/19/546 · 359 373/22/21 · 373 417/23/26 · 409 456/25/1 · 389 440/24/8 · 419 522/26/1 · 421 496/26/1 · 401 465/25/6 · 457 593/28/1 · 331 300/20/155 · 281 227/17/1236 · 353 365/22/496 · 337 330/21/1477 · 269 191/16/3334.
  Cross-check with note 153: 401 = 465 / 25 / 6, 337 base 330, 409 base 456 agree.
- Plan (note 156): K11 runs k11-p601a in the gap after p607a; after READ PASS and install, pause-active p601a at its next checkpoint, start k11-p379a, one at a time in the order above; resume p601a after group A. Any N or km1 difference = stop and write. Office p337/p409 km1.json check still open (Hesper TODO).
END LETTER
