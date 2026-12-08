# -*- coding: utf-8 -*-
"""独立校验知识库数据完整性与统计口径。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

sources = json.loads((DATA / "sources.json").read_text(encoding="utf-8"))
elements = json.loads((DATA / "elements.json").read_text(encoding="utf-8"))
relations = json.loads((DATA / "relations.json").read_text(encoding="utf-8"))
summary = json.loads((DATA / "summary.json").read_text(encoding="utf-8"))

errors = []
sids = {s["id"] for s in sources}
eids = {e["id"] for e in elements}
allowed_rel = {"proposes", "cites", "influences", "evolves_to", "disseminates", "critiques", "belongs_to", "applies"}

if len(sids) != len(sources):
    errors.append("来源 ID 重复")
if len(eids) != len(elements):
    errors.append("知识元 ID 重复")
for e in elements:
    if not e.get("source_ids"):
        errors.append(f"{e['id']} 无来源")
    for sid in e["source_ids"]:
        if sid not in sids:
            errors.append(f"{e['id']} 引用不存在来源 {sid}")
for r in relations:
    if r["type"] not in allowed_rel:
        errors.append(f"未知关系类型 {r['type']}")
    if r["source"] not in eids or r["target"] not in eids:
        errors.append(f"悬挂关系 {r}")
    if r["source"] == r["target"]:
        errors.append(f"自环关系 {r}")

expected = {
    "sources": len(sources),
    "elements": len(elements),
    "relations": len(relations),
}
for k, v in expected.items():
    if summary.get(k) != v:
        errors.append(f"summary.{k} 不一致：{summary.get(k)} != {v}")

source_types = {t: sum(1 for s in sources if s["type"] == t) for t in {s["type"] for s in sources}}
if source_types != summary["sources_by_type"]:
    errors.append("来源类型统计不一致")
element_types = {t: sum(1 for e in elements if e["type"] == t) for t in {e["type"] for e in elements}}
if element_types != summary["elements_by_type"]:
    errors.append("知识元类型统计不一致")
rel_types = {t: sum(1 for r in relations if r["type"] == t) for t in {r["type"] for r in relations}}
if rel_types != summary["relations_by_type"]:
    errors.append("关系类型统计不一致")

print("SOURCES", len(sources), source_types)
print("ELEMENTS", len(elements), element_types)
print("RELATIONS", len(relations), rel_types)
if errors:
    print("VALIDATION_FAILED")
    for e in errors:
        print(" -", e)
    raise SystemExit(1)
print("VALIDATION_OK 来源可回溯 / 关系无悬挂 / 统计口径一致")
