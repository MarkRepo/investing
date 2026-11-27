"""一次性：合并预筛 + 5 个深评分片 → scores.yaml。预筛规则见 report.md「漏斗」节。"""
import json, yaml, pathlib
from prism.scripts import radar as r
D = pathlib.Path("prism/radar/scans/2026-11-01")
u = r.read_universe()["industries"]
drv = (D / "drivers.md").read_text(encoding="utf-8")
pos = json.load(open(D / "_positions.json"))
HURT = {"cn-steel","cn-building-materials","cn-real-estate","cn-tourism","us-homebuilders","us-airlines",
        "us-solar","us-clean-energy","us-mortgage-reit","us-healthcare-services","us-software-ai-agent",
        "cn-consumer-electronics-ai"}
LOW_ELASTICITY = {"cn-banks","us-regional-banks","us-utilities","us-datacenter-reit","cn-coal","cn-aluminum",
                  "cn-oil-petrochem","cn-home-appliance","us-agriculture","us-oilfield-services"}
shards = {}
for f in sorted((D / "_shards").glob("*.yaml")):
    for ind in (yaml.safe_load(open(f)) or {}).get("industries", []):
        shards[ind["slug"]] = ind
out = []
for i in u:
    s = i["slug"]
    if s in shards:
        out.append(shards[s]); continue
    p = pos.get(s)
    ptxt = f"ETF ret250={p['ret250']}% pos={p['pos_pct']}" if p and "error" not in p else "无ETF"
    if s in HURT:
        note = f"本期驱动力列为受损方（M1/G1/M3/M4），{ptxt}"
    elif s in LOW_ELASTICITY:
        note = f"与驱动力挂钩但结构性低弹性（大市值/防御/重资产），1–2 年 5x 基础概率极低，{ptxt}"
    elif s in drv:
        note = f"驱动力提及但未进深评，{ptxt}"
    else:
        note = f"未与本期任何驱动力挂钩，{ptxt}"
    out.append({"slug": s, "status": "not_evaluated", "note": note})
data = {"scan_date": "2026-11-01", "industries": out}
data["top5"] = r.top_n(data, 5)
data["dropped"] = []
data["dropped_none_reason"] = "首期：状态机无在册候选，无可淘汰对象"
yaml.safe_dump(data, open(D / "scores.yaml", "w"), allow_unicode=True, sort_keys=False, width=200)
print("shards:", len(shards), "total:", len(out), "top5:", data["top5"])
errs = r.validate_scores(data)
print("validate:", errs if errs else "[] OK")
