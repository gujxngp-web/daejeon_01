"""voc_units.json의 코드를 집계해 data/voc_codes.json으로 저장한다."""
import json
from collections import Counter, defaultdict
from pathlib import Path

base = Path(__file__).parent / "data"
units = json.loads((base / "voc_units.json").read_text(encoding="utf-8"))["units"]

n = len(units)
code_count = Counter(c for u in units for c in u["codes"])
by_group = defaultdict(dict)
for code, cnt in code_count.most_common():
    group, name = code.split(":", 1)
    by_group[group][name] = {"count": cnt, "share": f"{cnt}/{n} ({cnt / n:.0%})",
                             "units": [u["id"] for u in units if code in u["codes"]]}
src_count = Counter(u["src"] for u in units)

out = {"denominator": f"근거 단위 n={n} (리뷰 건수 아님)", "by_group": by_group,
       "units_per_source": dict(src_count)}
(base / "voc_codes.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"n={n}")
for group, codes in by_group.items():
    print(group, {k: v["count"] for k, v in codes.items()})
