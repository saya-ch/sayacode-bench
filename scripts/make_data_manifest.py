"""生成封存数据的校验清单。

口径必须和 analyze_ab.collect() 一致——之前用「排除 _retry/abandoned 目录」
数出 287/146，而权威口径是 296/160（去重后的 (agent, task) 对）。
一个和结论打架的 manifest 比没有 manifest 更糟。

hash 覆盖每条记录的 (agent, task, reward, status, classify)，
任何人拿到同一份数据重跑 get 到同样的 sha 即证明数据未被改动。
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

BENCH = Path(r"C:\develop\sayacode-bench")
sys.path.insert(0, str(BENCH / "scripts"))

from analyze_ab import AGENTS, classify, collect  # noqa: E402

ROOTS = {
    "prov2-100x4": Path(r"C:\sb\hard\ab-ctx\prov2-100x4"),
    "prov2-40x4": Path(r"C:\sb\hard\ab-ctx\prov2-40x4"),
}
OUT = BENCH / "docs" / "data-manifest.json"


def main() -> None:
    result: dict[str, object] = {
        "schema": "authoritative-collect-v1",
        "generated": "2026-11-30",
        "note": "counts match analyze_ab.collect(): unique (agent,task) pairs; "
        "sha256 covers reward+status+classification per pair",
    }

    for name, root in ROOTS.items():
        rows = collect(root)
        payload = []
        for agent in AGENTS:
            for tid in sorted(rows.get(agent, {})):
                row = rows[agent][tid]
                payload.append(
                    "|".join(
                        [
                            agent,
                            tid,
                            str(row.get("reward")),
                            str(row.get("status")),
                            classify(row),
                        ]
                    )
                )
        digest = hashlib.sha256("\n".join(sorted(payload)).encode()).hexdigest()
        all_tasks = {t for agent in AGENTS for t in rows.get(agent, {})}
        result[name] = {
            "agent_task_pairs": len(payload),
            "tasks": len(all_tasks),
            "verdict_sha256": digest,
        }
        print(f"{name}: {len(payload)} pairs / {len(all_tasks)} tasks / sha={digest[:16]}")

    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
