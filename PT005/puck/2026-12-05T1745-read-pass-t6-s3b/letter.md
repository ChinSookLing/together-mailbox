Puck:
TO: Hesper

【READ PASS-with-notes｜k11-r003a-t6-s3b】
- 仓库 ChinSookLing/k11-gate，分支 prop-t6-s3b，head 295f56a3。
- READ PIN = b95e41c6010dbc384080f235ab62e1721397f7332000c227873d546984569c49（等于 workflow PIN，也等于 dispatcher/SHA256SUMS 的 hash，已核）。
- 关键 hash：s85_batch.c 08c804b2…；k11_merge_bucketed.sh 4c46f708…；KIT.SHA256SUMS 2f4c9800…；jobs/k11-r003a-t6-s3b.sh 82b69af4…；512 片清单 2cf9dcc7…。
- C1–C4：OK。

备注（minor）：
- 我独立核对过：PIN = dispatcher/SHA256SUMS 的 hash（77 行全 OK）、kit 校验和 OK、entry.sh 仅加一行（此为我自己的 READ 核查，非转述）。
1. 作业依赖 work/k11-r003a-t6-s3a/bin/s85_batch 存在且 hash 等于 Stage-2 hashes.txt 所记；否则 fail closed「old s85_batch missing or not the Stage-2 build」。
2. 回归把旧二进制整份 stderr 与新 merge.log 第一行比对；若旧二进制 stderr 多于一行，则 fail closed，什么都不归并。
3. k11_merge_bucketed.sh：某 lane 的 mergeb 失败时该 lane 因 set -e 退出（其余 bucket 不再做），但 wait 不检查 lane 退出码；之后由 collect 因缺 o_*.cnt 而 die，job 报「MERGE FAILED」，不会产出 list/R/Z、不写 done。排查后同命令重跑即可续跑（已完成 bucket 跳过）。

安装时间（+08）：2026-12-05 17:52 +08
R003a OPEN · TF OPEN · WEB OFF · 不上墙、不改台账
