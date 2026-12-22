#!/usr/bin/env python3
"""Puck four-eyes check for PT-005 chair note 149 (mailbox aef58190): office p569 and K11 p599.

Derived by Puck from puck_four_eyes.py (sha256 492216db4eb69c0527fb7f3d391527e7d7d79f5f9d9ace07efe574e35864c26f,
used for the six primes of note 148). Same parser and compare; only the prime list, input paths and
the chair's input-hash list changed.

Written by Puck from scratch for this check. It does not import, read or run the
chair's cmp_allik.py. Standard library only.

Usage:
  python3 puck_four_eyes.py <verify_dir> <out.json>

<verify_dir> layout (as prepared by Puck on 2026-12-22):
  arch/evidence15_<p>_s0.tgz          Allikvere archives (Zenodo 10.5281/zenodo.23304361)
  zenodo_SHA256SUMS_local_copy.txt    Allikvere's published SHA256SUMS.txt (md5 checked vs Zenodo record)
  k11/checkpoint__k11-p<P>a__ir.jsonl / __km1.json     K11 results, checkpoint 48491845452
  ogres/results__collect__47057718665__p571__ir.jsonl  office p571 collect
  ogres/results__collect__47057718665__p571__run571.log.tail  office p571 km1 line
  mb/PT005/opus/joblists/p<p>-jobs.txt
  mb/PT005/opus/allik-verify/our_inputs_sha256_521_523_569_599.txt
"""
import hashlib, io, json, os, re, sys, tarfile
from collections import Counter

PRIMES = [(569, "office"), (599, "K11")]
HESPER_DIR = "mb/PT005/hesper/2026-12-22T2050-note148-irs-p599a-done-p577a-started"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def our_path(root, p, side):
    if side == "K11":
        return os.path.join(root, HESPER_DIR, f"k11-p{p}a", "ir.jsonl")
    return os.path.join(root, HESPER_DIR, f"office-p{p}", "ir.jsonl")

def read_ours(path):
    jobs, problems = {}, []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                problems.append(f"blank line {n}"); continue
            try:
                d = json.loads(line)
            except Exception as e:
                problems.append(f"bad JSON line {n}: {e}"); continue
            key = (int(d["r"]), int(d["s"]))
            if key in jobs:
                problems.append(f"duplicate job {key} at line {n}")
            jobs[key] = d
    return jobs, problems

def read_joblist(path):
    s, dup = set(), 0
    for line in open(path, encoding="utf-8"):
        if not line.strip():
            continue
        a, b = line.split()
        k = (int(a), int(b))
        if k in s:
            dup += 1
        s.add(k)
    return s, dup

def read_archive(path):
    """Return dict of member path (relative to out15_<p>/) -> bytes, plus top-level extras."""
    members = {}
    with tarfile.open(path, "r:gz") as tf:
        for m in tf:
            if not m.isfile():
                continue
            data = tf.extractfile(m).read()
            name = m.name[2:] if m.name.startswith("./") else m.name
            members[name] = data
    return members

def parse_his(members, p):
    pre = f"out15_{p}/"
    rel = {k[len(pre):]: v for k, v in members.items() if k.startswith(pre)}
    res = {"problems": []}
    # inner manifest
    man = json.loads(rel["MANIFEST_SHA256.json"])
    bad = 0; checked = 0; missing = 0
    external = {}
    src = {}
    if "SOURCES15_SHA256.txt" in members:
        for line in members["SOURCES15_SHA256.txt"].decode().splitlines():
            if line.strip():
                h0, n0 = line.split()
                src[os.path.basename(n0)] = h0
    for k, h in man.items():
        if k.startswith("../"):
            # binaries are not shipped inside the archive; cross-check against SOURCES15_SHA256.txt
            external[k[3:]] = {"manifest": h, "sources_list": src.get(k[3:]),
                               "agree": src.get(k[3:]) == h}
            continue
        data = rel.get(k)
        if data is None:
            missing += 1; continue
        checked += 1
        if hashlib.sha256(data).hexdigest() != h:
            bad += 1
    listed = set(k for k in man if not k.startswith("../"))
    unlisted = sorted(k for k in rel if k not in listed and k not in ("MANIFEST_SHA256.json",))
    res["manifest"] = {"entries": len(man), "checked": checked, "hash_bad": bad, "missing_members": missing,
                       "external_binaries": external,
                       "members_not_in_manifest": unlisted}
    summ = json.loads(rel["SUMMARY.json"])
    res["summary"] = {"status": summ.get("status"), "p": summ.get("gate", {}).get("p"),
                      "base_family": summ.get("base_family"), "cascade": summ.get("cascade")}
    res["gate_closed_file"] = "GATE_CLOSED" in rel
    jobs = {}
    rx_log = re.compile(r"root=(\d+) sub=(\d+) .*?nodes=(\d+)")
    rx_stats = re.compile(r"done: rows=(\d+) survivors=(\d+)")
    for name, data in rel.items():
        m = re.fullmatch(r"rows_ir/ir_(\d+)_(\d+)\.txt\.log", name)
        if not m:
            continue
        r, s = int(m[1]), int(m[2])
        txt = data.decode()
        mm = rx_log.search(txt)
        if not mm or (int(mm[1]), int(mm[2])) != (r, s):
            res["problems"].append(f"log header mismatch {name}: {txt[:80]!r}"); continue
        nodes = int(mm[3])
        st = rel.get(f"filt/ir_{r}_{s}.stats")
        rows_file = rel.get(f"rows_ir/ir_{r}_{s}.txt")
        if st is None or rows_file is None:
            res["problems"].append(f"missing stats/rows for {(r, s)}"); continue
        ms = rx_stats.search(st.decode())
        rows, surv = int(ms[1]), int(ms[2])
        nrows_file = sum(1 for l in rows_file.decode().splitlines() if l.strip())
        if nrows_file != rows:
            res["problems"].append(f"rows file count {nrows_file} != stats rows {rows} for {(r, s)}")
        jobs[(r, s)] = {"nodes": nodes, "rows": rows, "survivors": surv}
    res["jobs"] = jobs
    # km1
    km1_logs = [n for n in rel if re.fullmatch(r"rows_km1/km1_\d+\.txt\.log", n)]
    res["km1_roots_files"] = len(km1_logs)
    return res

def main():
    root, out = sys.argv[1], sys.argv[2]
    zen = {}
    for line in open(os.path.join(root, "zenodo_SHA256SUMS_local_copy.txt")):
        h, n = line.split(); zen[n] = h
    chair_inputs = {}
    for line in open(os.path.join(root, "mb/PT005/opus/allik-verify/our_inputs_sha256_521_523_569_599.txt")):
        h, n = line.split(); chair_inputs[n] = h
    report = {"primes": []}
    for p, side in PRIMES:
        R = {"p": p, "side": side}
        op = our_path(root, p, side)
        R["our_file"] = os.path.relpath(op, root)
        R["our_sha256"] = sha256(op)
        ck = f"{'k11' if side == 'K11' else 'off'}_{p}.jsonl"
        R["chair_listed_sha256"] = chair_inputs.get(ck)
        R["our_sha_matches_chair_list"] = R["our_sha256"] == chair_inputs.get(ck)
        ours, probs = read_ours(op)
        R["our_parse_problems"] = probs
        R["our_jobs"] = len(ours)
        R["our_sum_rows"] = sum(d["rows"] for d in ours.values())
        R["our_sum_nodes"] = sum(d["nodes"] for d in ours.values())
        R["our_sum_casc_rows"] = sum(d["casc_rows"] for d in ours.values())
        R["our_sum_casc_survivors"] = sum(d["casc_survivors"] for d in ours.values())
        R["our_sum_n_survivor_lines"] = sum(d["n_survivor_lines"] for d in ours.values())
        R["our_rows_ne_casc_rows"] = sum(1 for d in ours.values() if d["rows"] != d["casc_rows"])
        jl, jdup = read_joblist(os.path.join(root, f"mb/PT005/opus/joblists/p{p}-jobs.txt"))
        R["joblist_jobs"] = len(jl); R["joblist_duplicates"] = jdup
        R["our_jobs_not_in_joblist"] = sorted(set(ours) - jl)
        R["joblist_jobs_missing_from_ours"] = sorted(jl - set(ours))
        if side == "K11":
            k = json.load(open(os.path.join(root, HESPER_DIR, f"k11-p{p}a", "km1.json")))
            R["our_km1"] = {"roots": k["roots"], "covers": k["covers"], "ext_rows": k["ext_rows"],
                            "ext_survivors": k["ext_survivors"]}
            done = open(os.path.join(root, HESPER_DIR, f"k11-p{p}a", f"k11-p{p}a.done")).read().strip()
            R["our_done_flag"] = done
        else:
            tail = open(os.path.join(root, "ogres", f"results__collect__51059484313__p{p}__run{p}.log.tail")).read()
            m = re.search(r"km1: \{'roots': (\d+), 'covers': (\d+).*?'ext_rows': (\d+), 'ext_survivors': (\d+)\}", tail)
            R["our_km1"] = {"roots": int(m[1]), "covers": int(m[2]), "ext_rows": int(m[3]), "ext_survivors": int(m[4])}
            R["our_done_flag"] = open(os.path.join(root, HESPER_DIR, f"office-p{p}", f"p{p}.done")).read().strip()
            R["our_km1_extract"] = open(os.path.join(root, HESPER_DIR, f"office-p{p}", "km1.extract.txt")).read().strip()
        ap = os.path.join(root, "arch", f"evidence15_{p}_s0.tgz")
        R["archive"] = os.path.relpath(ap, root)
        R["zenodo_manifest_sha256"] = zen.get(f"evidence15_{p}_s0.tgz")
        if not os.path.exists(ap):
            R["archive_status"] = "NOT AVAILABLE on box (Zenodo download failed)"
            R["compare"] = "NOT DONE"
            report["primes"].append(R); continue
        R["archive_sha256"] = sha256(ap)
        R["archive_matches_zenodo_manifest"] = R["archive_sha256"] == R["zenodo_manifest_sha256"]
        try:
            members = read_archive(ap)
        except Exception as e:
            R["archive_status"] = f"cannot read archive: {e}"
            R["compare"] = "NOT DONE"
            report["primes"].append(R); continue
        his = parse_his(members, p)
        hj = his["jobs"]
        R["his_manifest"] = his["manifest"]
        R["his_summary_status"] = his["summary"]["status"]
        R["his_summary_p"] = his["summary"]["p"]
        R["his_gate_closed_file"] = his["gate_closed_file"]
        bf = his["summary"]["base_family"] or {}
        R["his_summary_base_family"] = bf
        R["his_jobs"] = len(hj)
        R["his_sum_rows"] = sum(v["rows"] for v in hj.values())
        R["his_sum_nodes"] = sum(v["nodes"] for v in hj.values())
        R["his_sum_survivors"] = sum(v["survivors"] for v in hj.values())
        R["his_km1_roots_files"] = his["km1_roots_files"]
        R["his_parse_problems"] = his["problems"]
        common = set(ours) & set(hj)
        diffs = []
        for key in sorted(common):
            o, h = ours[key], hj[key]
            d = {}
            if o["nodes"] != h["nodes"]: d["nodes"] = [o["nodes"], h["nodes"]]
            if o["rows"] != h["rows"]: d["rows"] = [o["rows"], h["rows"]]
            if o["casc_survivors"] != h["survivors"]: d["survivors"] = [o["casc_survivors"], h["survivors"]]
            if d:
                diffs.append({"job": list(key), **d})
        R["matched_jobs"] = len(common) - len(diffs)
        R["mismatch_jobs"] = len(diffs)
        R["first_diffs"] = diffs[:10]
        R["jobs_only_in_ours"] = sorted(set(ours) - set(hj))
        R["jobs_only_in_his"] = sorted(set(hj) - set(ours))
        R["his_jobs_equal_joblist"] = set(hj) == jl
        km1_cmp = {
            "roots": [R["our_km1"]["roots"], bf.get("km1_jobs"), his["km1_roots_files"]],
            "covers": [R["our_km1"]["covers"], bf.get("km1_rooted_covers")],
        }
        R["km1_compare_ours_vs_his"] = km1_cmp
        ok = (R["archive_matches_zenodo_manifest"] and his["manifest"]["hash_bad"] == 0
              and his["manifest"]["missing_members"] == 0 and not his["problems"] and not probs
              and len(diffs) == 0 and not R["jobs_only_in_ours"] and not R["jobs_only_in_his"]
              and R["our_km1"]["roots"] == bf.get("km1_jobs") == his["km1_roots_files"]
              and R["our_km1"]["covers"] == bf.get("km1_rooted_covers")
              and R["his_summary_status"] == "GATE_CLOSED" and R["his_summary_p"] == p)
        R["compare"] = "PASS" if ok else "FAIL"
        report["primes"].append(R)
    json.dump(report, open(out, "w"), indent=1)
    for R in report["primes"]:
        print(R["p"], R["side"], "our_jobs", R["our_jobs"], "sha_ok", R["our_sha_matches_chair_list"],
              "joblist", R["joblist_jobs"], "compare", R["compare"],
              "matched", R.get("matched_jobs"), "mismatch", R.get("mismatch_jobs"),
              "only_ours", len(R.get("jobs_only_in_ours", [])), "only_his", len(R.get("jobs_only_in_his", [])))

if __name__ == "__main__":
    main()
