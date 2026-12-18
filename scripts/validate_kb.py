#!/usr/bin/env python3
"""Automated consistency validator for Design-Knowledge-Base."""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def load_json(rel: str):
    path = ROOT / rel
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def main() -> int:
    errors = []
    warnings = []

    kb = load_json("data/kb.json")
    sr = load_json("data/style-relations.json")
    vr = load_json("data/visual-recipes.json")
    cm = load_json("data/compatibility-matrix.json")
    ep = load_json("data/extended-prompts.json")
    cg = load_json("data/cinematography-grammar.json")
    ds = load_json("data/deconstruction-schema.json")
    lg = load_json("data/lighting-grammar.json")
    ct = load_json("data/craft-tokens.json")

    # 1. kb.json counts & original statistical invariants
    article_sites = [s for s in kb["sites"] if s["source"] == "article"]
    supp_sites = [s for s in kb["sites"] if s["source"] == "supplement"]
    if len(article_sites) != 100:
        errors.append(f"article_sites expected 100, got {len(article_sites)}")
    if len(kb["styles"]) != 29:
        errors.append(f"core styles expected 29, got {len(kb['styles'])}")
    if kb["meta"]["counts"]["article_sites"] != len(article_sites):
        errors.append("meta.counts.article_sites mismatch")
    if kb["meta"]["counts"]["supplement_sites"] != len(supp_sites):
        errors.append("meta.counts.supplement_sites mismatch")
    if kb["meta"]["counts"]["styles"] != len(kb["styles"]):
        errors.append("meta.counts.styles mismatch")

    # 2. sites.csv sync with kb.json
    with (DATA / "sites.csv").open(encoding="utf-8", newline="") as f:
        csv_rows = list(csv.DictReader(f))
    kb_site_ids = [s["id"] for s in kb["sites"]]
    csv_site_ids = [r["id"] for r in csv_rows]
    if kb_site_ids != csv_site_ids:
        errors.append(f"sites.csv IDs mismatch kb.json ({len(csv_site_ids)} vs {len(kb_site_ids)})")

    # 3. Style keys and cross-references
    core_keys = {s["key"] for s in kb["styles"]}
    ext_keys = {e["key"] for e in sr["entries"]}
    if core_keys & ext_keys:
        errors.append(f"Duplicate keys between core and extension: {sorted(core_keys & ext_keys)}")
    all_style_keys = core_keys | ext_keys
    valid_types = set(sr["style_types"])
    recipe_ids = {r["id"] for r in vr["recipes"]}

    for entry in sr["entries"]:
        if entry["style_type"] not in valid_types:
            errors.append(f"style-relations[{entry['key']}]: invalid style_type {entry['style_type']}")
        if not entry.get("references"):
            errors.append(f"style-relations[{entry['key']}]: missing references")
        for rel in entry.get("relations", []):
            tgt = rel["target"]
            if tgt not in all_style_keys and tgt not in recipe_ids:
                errors.append(f"style-relations[{entry['key']}]: unknown relation target {tgt}")

    # 4. visual-recipes.json
    for r in vr["recipes"]:
        if r["primary"] not in all_style_keys:
            errors.append(f"recipe {r['id']}: unknown primary {r['primary']}")
        for sec in r.get("secondary", []):
            if sec not in all_style_keys:
                errors.append(f"recipe {r['id']}: unknown secondary {sec}")

    # 5. compatibility-matrix.json
    for pair in cm["style_pairs"]:
        for side in ("style_a", "style_b"):
            if pair[side] not in all_style_keys:
                errors.append(f"compatibility pair: unknown {side}={pair[side]}")
        if pair.get("recipe_id") and pair["recipe_id"] not in recipe_ids:
            errors.append(f"compatibility pair: unknown recipe_id={pair['recipe_id']}")

    # 6. extended-prompts.json
    req_tokens = {
        "layout_tokens", "geometry_tokens", "palette_tokens",
        "material_tokens", "treatment_tokens", "lighting_tokens", "identity_guard"
    }
    for p in ep["prompts"]:
        if p["style_key"] not in all_style_keys:
            errors.append(f"extended-prompts: unknown style_key {p['style_key']}")
        missing_tok = req_tokens - set(p.get("modular_tokens", {}).keys())
        if missing_tok:
            errors.append(f"extended-prompts[{p['style_key']}]: missing modular_tokens {sorted(missing_tok)}")

    # 7. cinematography-grammar, deconstruction-schema, lighting-grammar & craft-tokens structural checks
    if len(cg.get("decision_steps", [])) != 6:
        errors.append("cinematography-grammar must define 6 decision_steps")
    if len(ds.get("dimensions", [])) != 7:
        errors.append("deconstruction-schema must define 7 dimensions (D1-D7)")
    if len(lg.get("decision_steps", [])) != 5:
        errors.append("lighting-grammar must define 5 decision_steps")

    compat_buckets = lg.get("style_lighting_compatibility", {})
    seen_compat_keys = set()
    for bucket, keys in compat_buckets.items():
        for k in keys:
            if k not in all_style_keys:
                errors.append(f"lighting-grammar compatibility[{bucket}]: unknown style_key {k}")
            if k in seen_compat_keys:
                errors.append(f"lighting-grammar compatibility: duplicate style_key {k}")
            seen_compat_keys.add(k)
    missing_compat = sorted(all_style_keys - seen_compat_keys)
    if missing_compat:
        errors.append(f"lighting-grammar compatibility missing style_keys: {missing_compat}")

    setup_ids = {s["id"] for s in lg.get("lighting_setups", [])}
    optic_ids = {o["id"] for o in lg.get("optical_phenomena", [])}
    for s in lg.get("lighting_setups", []):
        for k in s.get("avoid_styles", []):
            if k not in all_style_keys:
                errors.append(f"lighting-grammar setup[{s['id']}]: unknown avoid_style {k}")
    for rec in lg.get("lighting_recipes", []):
        for sid in rec.get("setups", []):
            if sid not in setup_ids:
                errors.append(f"lighting-grammar recipe[{rec['id']}]: unknown setup {sid}")
        for oid in rec.get("optics", []):
            if oid not in optic_ids:
                errors.append(f"lighting-grammar recipe[{rec['id']}]: unknown optic {oid}")
        if len(rec.get("optics", [])) > 2:
            errors.append(f"lighting-grammar recipe[{rec['id']}]: optics count exceeds max limit 2")

    valid_craft_cats = set(ct.get("categories", []))
    craft_token_ids = set()
    for tok in ct.get("tokens", []):
        craft_token_ids.add(tok["id"])
        if tok.get("category") not in valid_craft_cats:
            errors.append(f"craft-tokens[{tok['id']}]: invalid category {tok.get('category')}")
        for k in tok.get("avoid_styles", []):
            if k not in all_style_keys:
                errors.append(f"craft-tokens[{tok['id']}]: unknown avoid_style {k}")
    for pair in ct.get("material_contrast_pairs", []):
        for field in ("primary_material", "contrast_material"):
            if pair.get(field) not in craft_token_ids:
                errors.append(f"craft-tokens pair[{pair['id']}]: unknown {field}={pair.get(field)}")

    # 8. verification.tsv check for S17-S24, EXT-ANIME-*, cinematography, lighting & craft sources
    ver_ids = {}
    with (DATA / "verification.tsv").open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row.get("id"):
                ver_ids[row["id"]] = row.get("verdict", "")
    required_verified = [f"S{i}" for i in range(17, 25)] + [
        "EXT-ANIME-GUILTY-GEAR",
        "EXT-ANIME-SPIDER-VERSE",
        "EXT-ANIME-WING-IT",
        "EXT-ANIME-ORANGE",
        "EXT-ANIME-UFOTABLE",
        "EXT-CINE-FRAMED-INK",
        "EXT-LIGHT-CG-CINE",
        "EXT-LIGHT-BLENDER",
        "EXT-LIGHT-WIKI-REMBRANDT",
        "EXT-LIGHT-WIKI-CHIAROSCURO",
        "EXT-CRAFT-PHYSICALLYBASED",
        "EXT-CRAFT-BLENDER-BSDF",
        "EXT-HYBRID-UE-LUMEN",
        "EXT-HYBRID-ACES",
    ]
    for sid in required_verified:
        if ver_ids.get(sid) not in ("已核验", "verified"):
            errors.append(f"verification.tsv missing verified row for {sid}")
    for src in cg.get("verified_sources", []):
        if ver_ids.get(src["id"]) not in ("已核验", "verified"):
            errors.append(f"cinematography source {src['id']} not verified in verification.tsv")
    for src in lg.get("verified_sources", []):
        if ver_ids.get(src["id"]) not in ("已核验", "verified"):
            errors.append(f"lighting source {src['id']} not verified in verification.tsv")
    for src in ct.get("verified_sources", []):
        if ver_ids.get(src["id"]) not in ("已核验", "verified"):
            errors.append(f"craft source {src['id']} not verified in verification.tsv")

    # 9. llms.txt markdown file links exist
    llms_text = (ROOT / "llms.txt").read_text(encoding="utf-8")
    for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", llms_text):
        target = m.group(1)
        if not target.startswith("http") and not (ROOT / target).exists():
            errors.append(f"llms.txt broken link: {target}")

    summary = {
        "ok": len(errors) == 0,
        "counts": {
            "sites_total": len(kb["sites"]),
            "article_sites": len(article_sites),
            "supplement_sites": len(supp_sites),
            "core_styles": len(core_keys),
            "extension_styles": len(ext_keys),
            "recipes": len(vr["recipes"]),
            "extended_prompts": len(ep["prompts"]),
            "style_pairs": len(cm["style_pairs"]),
            "deliverables": len(cm["deliverable_constraints"]),
            "lighting_setups": len(lg["lighting_setups"]),
            "optical_phenomena": len(lg["optical_phenomena"]),
            "lighting_recipes": len(lg["lighting_recipes"]),
            "craft_tokens": len(ct["tokens"]),
            "material_contrast_pairs": len(ct["material_contrast_pairs"]),
        },
        "errors": errors,
        "warnings": warnings,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
