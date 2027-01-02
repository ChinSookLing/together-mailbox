#!/usr/bin/env python3
"""Puck A08 second-program four-eyes for PT-005 chair note 157 (mailbox 4246d48f):
K11 p577, K11 p607, K11 p379 and office p401 against Allikvere evidence15.

Derived by Puck from puck_four_eyes_569_599.py (sha256 625235f949966c644b36b0092b910758565b0201a96133ca1844d12aa59f8b35,
mailbox d8e29446). Same archive reader and per-job parser; changed: prime list, input paths,
km1 covers compared with his km1_covers_dedup (note 153 section 3), plus km1 dedup-cover content
check for p401 and checkpoint-copy checks.

Does not import, read or run the chair's cmp_allik.py. Standard library only.
Usage: python3 puck_second_check_577_607_379_401.py <second-check dir> <out.json>
"""
import hashlib, json, os, re, sys, tarfile

BASE = sys.argv[1]
OUT = sys.argv[2]
MB = "/workspace/together-mailbox"
KG = os.path.join(BASE, "k11-gate")

RUNS = [
    # p, side, our dir, checkpoint copies [(run id, path)], letter sha claims
    (577, "K11", "PT005/hesper/2026-12-29T1750-k11-p577a-done-p601-659-proposal/k11-p577a",
     [("52494708344", "k11/checkpoint/52494708344/checkpoint/k11-p577a"),
      ("53233009330", "k11/checkpoint/53233009330/checkpoint/k11-p577a"),
      ("53233175175", "k11/checkpoint/53233175175/checkpoint/k11-p577a"),
      ("53269409767", "k11/checkpoint/53269409767/checkpoint/k11-p577a")]),
    (607, "K11", "PT005/hesper/k11-p607a",
     [("53233009330", "k11/checkpoint/53233009330/checkpoint/k11-p607a"),
      ("53233175175", "k11/checkpoint/53233175175/checkpoint/k11-p607a"),
      ("53269409767", "k11/checkpoint/53269409767/checkpoint/k11-p607a")]),
    (379, "K11", "PT005/hesper/k11-p379a",
     [("53269409767", "k11/checkpoint/53269409767/checkpoint/k11-p379a")]),
    (401, "office", "PT005/puck/officepc/out401", []),
]
PINNED_HASHES_TXT = {
    "bgk15": "e5481fe40453f03f800943b5c738f771a12f686fd1996bee1feb9ed92c9f3809",
    "cascade_k15p": "735a06802a3baea5f46989bae8a5c5574fbf181766be3862b39f04c9367f9b2d",
    "cascade_filter_k_patched.cpp": "f17094dea9eb35cf749a5e91842468ff04ca3a3af34804405b743a123faad877",
}

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def read_ours(path):
    jobs, problems, lines = {}, [], 0
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            lines += 1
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
    return jobs, problems, lines

def read_archive(path):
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
    man = json.loads(rel["MANIFEST_SHA256.json"])
    bad = checked = missing = 0
    external = {}
    src = {}
    if "SOURCES15_SHA256.txt" in members:
        for line in members["SOURCES15_SHA256.txt"].decode().splitlines():
            if line.strip():
                h0, n0 = line.split()
                src[os.path.basename(n0)] = h0
    for k, h in man.items():
        if k.startswith("../"):
            external[k[3:]] = {"manifest": h, "sources_list": src.get(k[3:]), "agree": src.get(k[3:]) == h}
            continue
        data = rel.get(k)
        if data is None:
            missing += 1; continue
        checked += 1
        if hashlib.sha256(data).hexdigest() != h:
            bad += 1
    listed = set(k for k in man if not k.startswith("../"))
    unlisted = sorted(k for k in rel if k not in listed and k != "MANIFEST_SHA256.json")
    res["manifest"] = {"entries": len(man), "checked": checked, "hash_bad": bad, "missing_members": missing,
                       "external_binaries": external, "members_not_in_manifest": unlisted}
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
    res["km1_roots_files"] = len([n for n in rel if re.fullmatch(r"rows_km1/km1_\d+\.txt\.log", n)])
    ded = sorted(n for n in rel if re.fullmatch(r"rows_km1/dedup_\d+\.txt", n))
    res["km1_dedup_files"] = len(ded)
    res["km1_dedup_lines"] = sorted(l.strip() for n in ded for l in rel[n].decode().splitlines() if l.strip())
    return res

def main():
    zen = {}
    for line in open(os.path.join(BASE, "arch", "SHA256SUMS.fresh.txt")):
        h, n = line.split(); zen[n] = h
    report = {"runs": []}
    for p, side, ourdir, ckpts in RUNS:
        R = {"p": p, "side": side}
        d = os.path.join(MB, ourdir)
        op = os.path.join(d, "ir.jsonl")
        R["our_dir"] = ourdir
        R["our_sha256"] = sha256(op)
        ours, probs, lines = read_ours(op)
        R["our_ir_lines"] = lines
        R["our_parse_problems"] = probs
        R["our_jobs"] = len(ours)
        R["our_sum_rows"] = sum(x["rows"] for x in ours.values())
        R["our_sum_nodes"] = sum(x["nodes"] for x in ours.values())
        R["our_sum_casc_rows"] = sum(x["casc_rows"] for x in ours.values())
        R["our_sum_casc_survivors"] = sum(x["casc_survivors"] for x in ours.values())
        R["our_rows_ne_casc_rows"] = sum(1 for x in ours.values() if x["rows"] != x["casc_rows"])
        R["our_jobs_with_deep"] = sum(1 for x in ours.values() if x.get("deep"))
        k = json.load(open(os.path.join(d, "km1.json")))
        R["our_km1"] = {kk: k.get(kk) for kk in ("roots", "covers", "ext_rows", "ext_survivors")}
        R["our_km1_sha256"] = sha256(os.path.join(d, "km1.json"))
        R["our_km1_survivor_lines"] = k.get("survivor_lines")
        # our own SHA256SUMS (office p401)
        sums = os.path.join(d, "SHA256SUMS.txt")
        if os.path.exists(sums):
            chk = {}
            for line in open(sums):
                h, n = line.split()
                chk[n] = (sha256(os.path.join(d, n)) == h)
            R["our_SHA256SUMS_check"] = chk
        # binary hashes
        hp = os.path.join(d, "hashes.txt")
        if os.path.exists(hp):
            hh = {}
            for line in open(hp):
                h, n = line.split(); hh[n] = h
            R["our_hashes_txt"] = hh
            R["hashes_match_pinned_k11_build"] = hh == PINNED_HASHES_TXT
        else:
            R["our_hashes_txt"] = None
        # checkpoint copies
        cps = []
        for rid, cp in ckpts:
            cpd = os.path.join(KG, cp)
            ent = {"run": rid}
            for fn in ("ir.jsonl", "km1.json", "hashes.txt"):
                a = os.path.join(cpd, fn); b = os.path.join(d, fn)
                ent[fn] = (os.path.exists(a) and os.path.exists(b) and open(a, "rb").read() == open(b, "rb").read())
            cps.append(ent)
        R["checkpoint_copies_identical_to_mailbox"] = cps
        # job list if present
        jl = os.path.join(MB, f"PT005/opus/joblists/p{p}-jobs.txt")
        if os.path.exists(jl):
            s = set(); dup = 0
            for line in open(jl):
                if line.strip():
                    a, b = line.split(); kk = (int(a), int(b))
                    dup += kk in s; s.add(kk)
            R["joblist"] = {"sha256": sha256(jl), "jobs": len(s), "duplicates": dup,
                            "equal_our_job_set": s == set(ours)}
        # p401 dedup covers content
        dd = os.path.join(d, "km1_dedup.txt")
        our_dedup = None
        if os.path.exists(dd):
            our_dedup = sorted(l.strip() for l in open(dd) if l.strip())
            R["our_km1_dedup_lines"] = len(our_dedup)
        ap = os.path.join(BASE, "arch", f"evidence15_{p}_s0.tgz")
        R["archive_sha256"] = sha256(ap)
        R["zenodo_manifest_sha256"] = zen.get(f"evidence15_{p}_s0.tgz")
        R["archive_matches_zenodo_manifest"] = R["archive_sha256"] == R["zenodo_manifest_sha256"]
        his = parse_his(read_archive(ap), p)
        hj = his["jobs"]
        bf = his["summary"]["base_family"] or {}
        R["his_manifest"] = his["manifest"]
        R["his_summary_status"] = his["summary"]["status"]
        R["his_summary_p"] = his["summary"]["p"]
        R["his_gate_closed_file"] = his["gate_closed_file"]
        R["his_summary_base_family"] = bf
        R["his_summary_cascade"] = his["summary"]["cascade"]
        R["his_jobs"] = len(hj)
        R["his_sum_rows"] = sum(v["rows"] for v in hj.values())
        R["his_sum_nodes"] = sum(v["nodes"] for v in hj.values())
        R["his_sum_survivors"] = sum(v["survivors"] for v in hj.values())
        R["his_km1_roots_files"] = his["km1_roots_files"]
        R["his_km1_dedup_files"] = his["km1_dedup_files"]
        R["his_parse_problems"] = his["problems"]
        common = set(ours) & set(hj)
        diffs = []
        for key in sorted(common):
            o, h = ours[key], hj[key]
            dd_ = {}
            if o["nodes"] != h["nodes"]: dd_["nodes"] = [o["nodes"], h["nodes"]]
            if o["rows"] != h["rows"]: dd_["rows"] = [o["rows"], h["rows"]]
            if o["casc_survivors"] != h["survivors"]: dd_["survivors"] = [o["casc_survivors"], h["survivors"]]
            if dd_:
                diffs.append({"job": list(key), **dd_})
        R["matched_jobs"] = len(common) - len(diffs)
        R["mismatch_jobs"] = len(diffs)
        R["first_diffs"] = diffs[:10]
        R["jobs_only_in_ours"] = sorted(set(ours) - set(hj))
        R["jobs_only_in_his"] = sorted(set(hj) - set(ours))
        R["km1_compare"] = {
            "roots_ours_hisSummary_hisFiles": [R["our_km1"]["roots"], bf.get("km1_jobs"), his["km1_roots_files"]],
            "covers_ours_hisDedup_hisDedupFiles": [R["our_km1"]["covers"], bf.get("km1_covers_dedup"), his["km1_dedup_files"]],
            "his_km1_rooted_covers": bf.get("km1_rooted_covers"),
            "ext_rows_ours_his": [R["our_km1"]["ext_rows"], bf.get("km1_extension_rows")],
            "ext_survivors_ours_his": [R["our_km1"]["ext_survivors"], bf.get("level2_survivor_rows_ext")],
        }
        if our_dedup is not None:
            R["km1_dedup_content_equal_his"] = our_dedup == his["km1_dedup_lines"]
        ok = (R["archive_matches_zenodo_manifest"] and his["manifest"]["hash_bad"] == 0
              and his["manifest"]["missing_members"] == 0 and not his["problems"] and not probs
              and len(diffs) == 0 and not R["jobs_only_in_ours"] and not R["jobs_only_in_his"]
              and R["our_km1"]["roots"] == bf.get("km1_jobs") == his["km1_roots_files"]
              and R["our_km1"]["covers"] == bf.get("km1_covers_dedup") == his["km1_dedup_files"]
              and R["his_summary_status"] == "GATE_CLOSED" and R["his_summary_p"] == p
              and all(all(v for kk, v in c.items() if kk != "run") for c in cps)
              and (R["our_hashes_txt"] is None or R["hashes_match_pinned_k11_build"])
              and (our_dedup is None or R["km1_dedup_content_equal_his"]))
        R["verdict"] = "PASS" if ok else "FAIL"
        report["runs"].append(R)
    json.dump(report, open(OUT, "w"), indent=1)
    for R in report["runs"]:
        print(R["p"], R["side"], "lines", R["our_ir_lines"], "jobs", R["our_jobs"], "sha", R["our_sha256"][:12],
              "his", R["his_jobs"], "matched", R["matched_jobs"], "mismatch", R["mismatch_jobs"],
              "only_ours", len(R["jobs_only_in_ours"]), "only_his", len(R["jobs_only_in_his"]),
              "rows", R["our_sum_rows"], R["his_sum_rows"], "nodes", R["our_sum_nodes"], R["his_sum_nodes"],
              "surv", R["our_sum_casc_survivors"], R["his_sum_survivors"],
              "km1", R["km1_compare"], "verdict", R["verdict"])

if __name__ == "__main__":
    main()
