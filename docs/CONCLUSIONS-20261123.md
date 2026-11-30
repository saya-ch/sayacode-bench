# 评测工作收敛结论（2026-10-22 建仓 ～ 2026-11-30 封存）

> **状态：已停止、已清理、已封存。** 不再开新跑批。
>
> **本文定位**：历史评测工作的收尾记录，供内部追溯。**它不是对外成绩。**
> 按 [PROTOCOL-V2](PROTOCOL-V2.md) §1，**冻结签收（`lock_candidate`）从未执行**，
> 因此下列全部数字均为**开发期诊断**，不是可对外宣称的正式成绩
> （[RESULTS-LEDGER](RESULTS-LEDGER.md) §5.4）。
>
> **数字来源**：v2-325 / v4-327 / prov2-40x4 见 [RESULTS-LEDGER](RESULTS-LEDGER.md)
> （唯一权威台账）；prov2-100x4 见 [RESULT-PROV2-100X4](RESULT-PROV2-100X4.md)
> 与 [RESULT-PROV2-4AGENTS-FINAL](RESULT-PROV2-4AGENTS-FINAL.md)。
> **注意一个制度空档**：`RESULTS-LEDGER.md` 尚未收录 prov2-100x4（该批次未跑完，
> 按 ledger §7 的更新规则不能进台账），故本文涉及 100x4 的数字直接引自
> `RESULT-PROV2-100X4.md`，复算脚本 `scripts/analyze_ab.py`。
> 本文**只引用，不复制口径定义**。

## 1. 跑了什么、停在哪

| 批次 | 时间 | 设计 | 进度 |
|---|---|---|---|
| v2-325 | 11-02~05 | 40 题×2 repeat×4 agent（SAYACODE 3.2.5 本地 wheel）| 完成 |
| v4-327 | 11-06 | 40 题×2 repeat×单 agent（PyPI 3.2.7）| 完成，**无基线**，不存在配对比较 |
| prov2-40x4 | 11-10~11 | 40 题×1 repeat×4 agent（SAYACODE 3.3.0）| 完成 160 trial，内部调优用 |
| prov2-100x4 | 11-11~16 | 100 题×1 repeat×4 agent | **暂停在 74/100 题，296/400 trial**；26 题未跑 = 104 trial |

- 起点：仓库首提交 `2026-10-22 26bf454`；首次正式执行 `formal-240.log 2026/10/30 14:55`。
- 停止点：2026-11-23 清理评测容器与网络；2026-11-30 清理镜像、WSL 内第二套 Docker 栈与临时副本。
- **296/400 的口径**：含 `abandoned-*`（74 题是"四家都有记录（含 abandoned）"口径）；
  只算各 agent 主目录为 **287**，主目录题数为 69/70/74/74。

## 2. 能说的结论（全部可复算）

1. **任何一批内部都不能排名。** 三个**多 agent** 批次各六对 McNemar 全部不显著：
   v2-325 最小 p=0.070；prov2-40x4 最小 p=0.1094（MDE≈22pp）；
   prov2-100x4 最小 p=0.4545（MDE≈16.7–17.9pp，统一 25% 不一致率口径；
   按各对实测不一致率代入则为 13.4–19.5pp——`RESULT-PROV2-100X4.md` §6 指定前者为准）。

2. **两次未受控的重跑给出了不同的 agent 排序。**
   prov2-40x4（A 轮）与 prov2-100x4（B 轮）的前 40 题逐题对齐，可对齐题数
   31/36/37/38（**不是 40 题全对齐**；两批题集字段不完全一致，`memory_mb` 不同），
   不一致率 **24.3%–29.0%**。A 轮最优 claude-code 81.08%（30/37），
   B 轮最优 sayacode 70.59%（**24/34，仅 40 题子集**；74 题全量下 sayacode 的
   effective 是 77.42%（48/62）——两个分母不可混读）。
   **两轮条件未受控**：期间落了 4 个改变 agent 行为的代码提交、并发从 1 提到 2、
   Docker Desktop 反复崩溃，故该不一致率是**噪声上界**，不是纯噪声。
   纯噪声实验（代码+环境冻结重跑）**没做**。翻转方向还高度不对称
   （claude-code 9:0，Bonferroni 后 p=0.0039），提示可能存在**系统性位移而非抽样噪声**
   ——两种解释都指向"不能排名"，但归因未分离，**本文不选边**。

3. **在这份 100x4 数据里，两个诊断口径给出相反的 agent 位置。**
   四家的 infrastructure 条数悬殊（sayacode 12 / mini-swe 8 / claude 4 / opencode 2），
   于是 `all` 口径下 sayacode 落在第 3 位（64.9%），`effective`（排除 infra）
   口径下落第 1 位（77.42%）。
   **这不构成"口径决定名次"的一般规律**：① 协议对口径有既定优先级
   （`PROTOCOL-V2 §1`、ledger §1：planned 为主报、对外唯一可用；observed/partial 为辅助），
   `all`/`effective` 都是诊断口径、都不是对外口径；② 同一批 40x4 数据的三种口径给出
   **相同**排序（sayacode 在 all/effective/complete-case 下均为最后一名）。
   可以说的只有：**该批次不存在任何可信的位置**，两种口径都不能当结论引用。

4. **分仓库的判断也没有支撑。** 11 repo × 6 对 agent 的 Fisher 精确检验共 **63 个比较，
   0 个达到 p<0.05**（最小 p=0.0808，flipt 的 sayacode 5/5 vs mini-swe 3/7）。
   **未做多重比较校正**，所以这只能读作"没有证据表明有差异"，
   不能读作"各 repo 上确实无差异"。单格样本 1–13 题，Wilson 区间宽 35–81pp。

5. **`strict` 口径作废，Codex 整组作废，v1 结论作废。**
   `strict` 前提（verifier 不重置快照）被 642/642 个 `tests/test.sh:97-105` 证伪。
   旧"sayacode 与 opencode 持平（75.9% vs 75.7%）"是**分母口径错误**——
   把两条长跑零产出当基建失败删掉（分母 29→34），更正为 **64.71%**。

## 3. 不能说的

- 任何"谁更强/更弱"（总量表或分 repo 表）。
- 任何跨批次对照表读出的排名或差值（制品、时间、served 分布、并发、网络修复状态全不同）。
- **任何脱离批次、制品与口径的单个百分比**（如"78.8%""64.71%""77.42%"）——
  同一批同源数据换算法即差 2.4–6.8pp（ledger §5.5）。
- 把本文任何内容称为"对外成绩""正式成绩""已签收"——**冻结签收从未执行**。
- 暗示 40 题是独立/中立测试集——它是**开发迭代集**，SAYACODE 的提示词规则 R1–R5
  正是从这套题的失败个案调出的（**偏置方向对 SAYACODE 有利**），
  **独立 holdout 从未执行**（ledger §5.4 / STATUS §6.3）。
- "四组统一模型 hy3"作为**已验证事实**——该记录的数据源已不在本机，**不可复核**；
  只能写"按已有记录为 hy3/hy3-x，未复核"（ledger §5.6）。
- "78.8% 是可获取版本的分数"——它对应**从未发布到 PyPI** 的本地 3.2.5 wheel，
  第三方不可复现（STATUS §3）。
- 把结论外推到 hy3 以外的模型、pro-v2 以外的题库、medium 以外的难度。
- "3.2.7 修复无效"——作用面为零，Δ 无信息量（p=0.8145），只能说"未检出可测差异"。
- "题太浅所以无判别力"——这是待检验假设，未跑对照实验。
- Docker 崩溃根因——未定位（OOM 倾向排除但证据非日志化）。

## 4. 基建教训

**已修且已入库**（`C:\develop\sayacode-bench`）：
`c8dba0e`（网关缺 `/v1` 拦截、job 收尾吞通过 trial、timeout 误记 infra）、
`d6530ea`（musl 按 libc 选二进制 + worker 崩溃留 traceback）、
`d2b3f3f`（uv 指向预置 CPython 的绝对路径）、`d08d558`（预置 CPython 3.13）、
`c8aef61`（供应商 502 归 infrastructure）、`e0cd417`（`[ -x ]` 改为实跑 `--version`）、
`0a5e1c5`（`CANONICAL_MODEL` 收敛为 `connections.py` 单一来源 `auto-hy3`；
**此项已修**，`STATUS.md` §5.1 的"遗留隐患"表述已过期）。

**已修但未入库**：settled 机制 / 单实例锁 / 按 agent 并发 / 仓库交错题序，
实现只存在于 `C:\sb\tmp\run100\driver2.py` 与 `interleave.py`——
不是仓库内的"已修"，重跑需先补提交。

**未修**：
- musl 上 `sqlite-vec==0.1.9` 无 musllinux wheel 且无 sdist（上游依赖硬限制，
  仓库内无 workaround，`scripts/build_sqlite_vec_musl.py` 只是早期探针；
  `STATUS.md` §7.5 仍是待办）。在 100x4 中占 sayacode **12 条 infra 里的 5 条**，
  且按协议**不得从分母里悄悄剔除**。
- Docker Desktop 反复崩溃（根因未定位）。
- Desktop 的 `docker_data.vhdx` 未压缩（需管理员 `diskpart compact vdisk`，
  本次无权限执行）。

## 5. 数据位置与封存（2026-11-30）

| 内容 | 路径 | 规模 |
|---|---|---|
| prov2-100x4 原始输出 | `C:\sb\hard\ab-ctx\prov2-100x4` | 18,259 文件 / 4.90 GiB（5.26 GB）|
| prov2-40x4 原始输出 | `C:\sb\hard\ab-ctx\prov2-40x4` | 7,479 文件 / 2.43 GiB（2.61 GB）|
| ab-ctx 全量 | `C:\sb\hard\ab-ctx` | 40,522 文件 / 11.37 GiB（12.21 GB）|
| v2-325 / v4-327 权威结果根 | `C:\sb\hard\v2-325` / `C:\sb\hard\v4-327` | ledger §2.1 / §2.2 |
| 历史 zip 归档 | `C:\sb\archive\formal-240-v1-20261031.zip` | 996 MiB |
| v1 不可再生重建源 | `C:\sb\archive\reproduction\` | 655 KB（sha256 `d64a6525…`）|
| WSL v1 期产物 | `C:\sb\archive\wsl-v1-data\` | results 211 KB + artifacts 1.1 MB（tar.gz）|
| 批次状态 / 进度 | `C:\sb\tmp\run100\state3\` | 58 文件 / 0.78 MiB |
| run100 全目录 | `C:\sb\tmp\run100` | 172 文件 / 2.3 MB（可复算工具）|

> 单位同时给出 GiB 与十进制 GB，避免四舍五入后两头不靠。文件数是精确值。

**数据指纹**：`docs/data-manifest.json` 记录两份权威数据的 SHA256，
口径与 `analyze_ab.collect()` 一致（100x4 = 296 pairs/74 题，
40x4 = 160 pairs/40 题）；生成脚本 `scripts/make_data_manifest.py` 可随时复算。

### 5.1 `C:\sb\tmp\hard`（5.03 GiB → 0.78 GiB）

它**不是权威结果数据**（权威结果是 `C:\sb\hard\ab-ctx\*` 与 `hard\v2-325` / `v4-327`），
但也**不是纯中间产物**。保留项分三类：

| 类别 | 内容 | 为什么留 |
|---|---|---|
| **复算必需** | `cache/`（642 题任务缓存 + gold patch）、`wheel-release*`（含 v2-325 的 78.8% 对应的唯一制品 `sayacode-3.2.5-py3-none-any.whl`，PyPI 从未发布）| 删了现有数字既不可复算也不可复现 |
| **运行必需** | `py312/py313.tar.gz`、`claude-linux{,-musl}.tgz`、`opencode-linux-x64{,-musl}-1.19.5.tgz`（约 470 MB）| 容器内不可下载（GitHub 不可达），删了任何复跑都不可能 |
| **一次性副本** | 原约 4.4 GB（`ab-condensed` / `mech-pair` / `pipeline-*` / `real-baseline` / `token-ab` 等）| **2026-11-30 已删除** |

引用该路径的仓库文件为 **7 个**：`scripts/locked_agents.py`、`dataset_stats.py`、
`verify_slice_100.py`、`analyze_prov2_v2.py`、`analyze_prov2_4agents.py`、
`analyze_new_benchmark.py`、`src/sayacode_bench/adapter.py`。

## 6. 收尾动作（2026-11-23 / 11-30）

**Docker Desktop 侧（实测复核）**：评测容器 **0**、评测网络 **0**
（现存 `bridge`/`host`/`none`/`metergw_default`/`sql-docker-basics_default`）、
评测任务镜像 **0**（现存 `mysql:8.4`、`redis:7-alpine`）、build cache **0B**、
`docker_data.vhdx` 6.03 GiB。业务侧现存容器只有 `metergw-redis`/`metergw-mysql`
（均 Exited），**不存在 `sql-learn-*` 容器**。

**WSL 内第二套 Docker 栈（本次新发现并清理）**：
`C:\sb\wsl\sayacode-bench\ext4.vhdx` 13.44 GB 中，**11 GB 是 WSL 内独立的
containerd + docker-classic 栈**——Desktop 那套删干净 ≠ 全部删干净，
其 `meta.db` 里仍保留 `ghcr.io/scaleapi/swe-bench_pro-v2:instance_*` 的镜像记录。
2026-11-30 已清理：containerd 8.3 GB → 1.2 MB、docker-classic 1.7 GB → 240 KB，
并**注销了该 WSL 发行版**（`wsl --unregister sayacode-bench`），
13.44 GB 全部归还宿主。C 盘空闲 225.6 GB → **263.1 GB**。

**进程**：`driver2` / `watchdog` / `relay` / `run_formal_240` 全量扫描确认 **0 个**；
端口 17897 无监听（7897 是 Clash Verge 通用代理，非评测残留）。

**临时文件**：`C:\sb\tmp` **顶层** 20 个一次性实验副本目录已清（约 942 MB）；
顶层 73 个散落 `.log`/`.err`/`.msg` 已清；根文件只剩工具脚本
（.py 190 / .ps1 31 / .json 9 / .cmd 3 / .sh 2）。
现存目录 6 个：`run100`（可复算工具 + state）、`audit`（失败模式取证）、
`audit100`、`cost`、`slice`、`hard`（§5.1）。
递归仍余 419 个 `.log`/`.err`，分布在 `run100\state2|state3`（批次执行日志）
与 `tmp\hard` 各实验副本内部（trial 级原始日志）——**不清理**，删掉等于销毁取证材料。

**残留锁**：`state2\driver.lock`（2026-11-12）与 `state3\driver.lock` **均已清除**。

## 7. 未做事项（明确不补）

1. **把 prov2-100x4 的暂停结果正式并入 `RESULTS-LEDGER`**（或为其单列一份
   "未完成批次台账"并写明暂停口径）——目前存在"对外结论引用了一批评测数据、
   而唯一权威台账里没有这批数据"的**制度空档**。这是最高优先级的遗留。
2. 26 题 × 4 = 104 trial 未跑。
3. 代码+环境冻结的纯噪声重跑（10~20 题）未做。
4. `EVALUATION-PLAN` / `EXPERIMENT-DESIGN` 的"三 agent + Codex"口径未更新。
5. 驱动器侧四项改动未入库（见 §4）。
6. `ARCHIVE.md` §8 自列的 6 处账目缺陷未修。
7. `diskpart compact vdisk` 未执行（需管理员权限）。
