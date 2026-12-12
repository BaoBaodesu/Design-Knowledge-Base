"""个性化设计记忆的本地命令行入口。"""

import argparse
from collections import defaultdict
from contextlib import contextmanager
from datetime import date
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile


KB = Path(__file__).resolve().parents[1]
DIMENSIONS = "layout geometry palette typography materials motion pacing transition".split()
MEDIA = "video poster ui brand other".split()
CONTEXTS = "game_ua explainer social_short character_poster brand_film".split()
WEIGHTS = {"personal": Fraction(1), "client_aligned": Fraction(1, 2), "client_forced": Fraction(0)}
KINDS = ("work_final", "hard_rule", "series_spec")
ID = re.compile(r"[a-z0-9][a-z0-9_-]{0,63}\Z")
LOG = "feedback-log.jsonl"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(value):
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()


def day(value):
    result = date.fromisoformat(value)
    require(result.isoformat() == value, "日期须为 YYYY-MM-DD")
    return result


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def read_log(path):
    records = []
    for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        if line.strip():
            try:
                records.append(json.loads(line))
            except ValueError as exc:
                raise ValueError(f"{path.name}:{number} {exc}") from exc
    return records


def atomic_write(path, content):
    with NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n", dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        try:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
            handle.close()
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)


@contextmanager
def write_lock(root):
    with (root / ".write.lock").open("a+b") as handle:
        if os.name == "nt":
            import msvcrt

            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl

            fcntl.flock(handle, fcntl.LOCK_EX)
        yield


def configured_root(explicit):
    selected = explicit if explicit is not None else os.environ.get("DESIGN_MEMORY_DIR")
    if selected:
        return Path(selected).expanduser().resolve()
    defaults = [KB.parent / "design-memory", Path.home() / ".design-memory"]
    return next((path for path in defaults if (path / LOG).exists() or (path / "taste-profile.json").exists()), defaults[0])


def scope_key(scope):
    require(set(scope) == {"medium", "context"}, "scope 须包含 medium 与 context")
    require(scope["medium"] in [*MEDIA, "*"] and scope["context"] in [*CONTEXTS, "*"], "scope 枚举无效")
    return scope["medium"], scope["context"]


def text_value(value):
    return isinstance(value, str) and bool(value.strip())


def normalize_record(record, styles):
    kind, key, revision = (record[name] for name in ("kind", "key", "rev"))
    require(kind in KINDS and ID.fullmatch(key), "记录类型或 ID 无效")
    require(type(revision) is int and revision >= 1, "修订号须为正整数")
    confirmed = day(record["confirmed_on"])
    payload = record["payload"]
    if kind == "work_final":
        validate_work(payload, confirmed, styles)
        payload = {**payload, "votes": sorted(payload.get("votes", []), key=lambda v: (v["subject"], scope_key(v["scope"])))}
    elif kind == "hard_rule":
        require(type(payload["active"]) is bool and text_value(payload["rule"]), "硬规则须有原话和启用状态")
        scope_key(payload["scope"])
        require(payload.get("dimension") in [None, *DIMENSIONS], "硬规则维度无效")
    else:
        locks = payload["locked_dimensions"]
        strictness = payload["strictness"]
        require(strictness in {"lock_all", "lock_skeleton", "guide"}, "系列锁定模式无效")
        require(set(locks) <= set(DIMENSIONS) and all(map(text_value, locks.values())), "系列维度无效")
        require(strictness != "lock_all" or set(locks) == set(DIMENSIONS), "lock_all 须填写八维")
        require(all(text_value(slot) and text_value(value) for slot, value in payload.get("variable_slots", {}).items()), "可变槽须有默认值")
        require(all(ID.fullmatch(anchor) for anchor in payload.get("anchor_works", [])), "锚定作品 ID 无效")
    return {**record, "payload": payload}


def validate_work(work, confirmed, styles):
    require(text_value(work["title"]) and work["origin"] in WEIGHTS and work["medium"] in MEDIA, "作品标题、来源或媒介无效")
    require(work.get("context") in [None, *CONTEXTS] and type(work["nda"]) is bool, "作品情境或 NDA 标记无效")
    require(day(work["date"]) <= confirmed, "作品日期晚于确认日")
    require(all(map(text_value, work.get("aliases", []))), "作品别名无效")
    require(set(work.get("style_keys", [])) <= styles, "作品含未知公库风格")
    require(set(work.get("dimensions", {})) <= set(DIMENSIONS) and all(map(text_value, work.get("dimensions", {}).values())), "作品维度无效")
    thumbnail = work.get("thumbnail")
    if thumbnail is not None:
        require(not work["nda"], "NDA 作品不能登记缩略图")
        require(re.fullmatch(r"thumbs/[a-z0-9][a-z0-9_-]*\.(?:webp|jpg|jpeg)", thumbnail), "缩略图须使用 thumbs/ 内的相对文件名")
    exploration = work.get("exploration", {})
    offered, chosen = exploration.get("offered", False), exploration.get("chosen", False)
    require(type(offered) is bool and type(chosen) is bool and (not chosen or offered), "探索选项无效")
    votes = set()
    for vote in work.get("votes", []):
        dimension, name = vote["subject"].split("/", 1)
        valid_subject = name in styles if dimension == "style" else dimension in DIMENSIONS and ID.fullmatch(name)
        require(valid_subject and vote["verdict"] in ("like", "dislike"), "偏好主体或判断无效")
        key = vote["subject"], scope_key(vote["scope"])
        require(key not in votes, "同一作品的同一偏好与范围只能有一票")
        votes.add(key)
        require(day(vote["observed_on"]) <= confirmed and text_value(vote["reason"]), "偏好票日期或理由无效")
        require(vote.get("origin", work["origin"]) in WEIGHTS, "偏好票来源无效")
    assets = work.get("assets", {})
    for key, asset in assets.items():
        path = asset["path"]
        require(ID.fullmatch(key) and text_value(path) and not re.search(r"[:\\]|^/|(?:^|/)\.\.(?:/|$)", path), "素材须用相对于 PROJECTS_ROOT 的路径")
        duration = asset.get("duration_ms")
        require(duration is None or type(duration) is int and duration > 0, "素材时长无效")
    clips = set()
    for clip in work.get("clips", []):
        key = clip["clip_id"]
        require(ID.fullmatch(key) and key not in clips, "片段 ID 无效或重复")
        clips.add(key)
        require(clip["asset_ref"] in assets, "片段引用了未登记的素材")
        start, end = clip["start_ms"], clip["end_ms"]
        duration = assets[clip["asset_ref"]].get("duration_ms")
        require(type(start) is int and type(end) is int and 0 <= start < end
                and (duration is None or end <= duration), "片段时间区间无效")
        require(clip["dimensions"] and set(clip["dimensions"]) <= set(DIMENSIONS) and text_value(clip["reason"]), "片段须有维度及依据")


def load_records(raw, styles):
    chains = defaultdict(dict)
    for record in raw:
        record = normalize_record(record, styles)
        identity = record["kind"], record["key"]
        rev = record["rev"]
        require(rev not in chains[identity] or digest(chains[identity][rev]) == digest(record), f"{identity} 修订 {rev} 存在冲突")
        chains[identity][rev] = record
    result = []
    for identity, chain in sorted(chains.items()):
        parent = None
        previous_day = ""
        for expected, actual in enumerate(sorted(chain), 1):
            record = chain[actual]
            require(expected == actual and record["prev_digest"] == parent and previous_day <= record["confirmed_on"], f"{identity} 修订 {actual} 链不完整")
            previous_day = record["confirmed_on"]
            parent = digest(record)
            result.append(record)
    return result


def snapshot(records, as_of):
    latest = {(record["kind"], record["key"]): record["payload"] for record in records if day(record["confirmed_on"]) <= as_of}
    views = [{key: payload for (kind, key), payload in latest.items() if kind == match} for match in KINDS]
    works, _, series = views
    for key, work in works.items():
        require(not work.get("series") or work["series"] in series, f"{key} 引用了未知系列")
    for key, spec in series.items():
        require(set(spec.get("anchor_works", [])) <= works.keys(), f"{key} 引用了未知作品")
    return views


def distill(works, as_of):
    groups = defaultdict(list)
    exploration = {"offered": 0, "chosen": 0}
    for work in works.values():
        if not WEIGHTS[work["origin"]]:
            continue
        for option in exploration:
            exploration[option] += work.get("exploration", {}).get(option, False)
        for vote in work.get("votes", []):
            weight = min(WEIGHTS[work["origin"]], WEIGHTS[vote.get("origin", work["origin"])])
            if weight:
                groups[vote["subject"], scope_key(vote["scope"])].append((vote, weight))
    entries = []
    for (subject, scope), votes in groups.items():
        support, counts, original = [], [], []
        for verdict in ("like", "dislike"):
            side = [(vote, weight) for vote, weight in votes if vote["verdict"] == verdict]
            counts.append(len(side))
            original.append(sum(weight for _, weight in side))
            support.append(sum((weight * Fraction(180, 180 + (as_of - day(vote["observed_on"])).days) for vote, weight in side), Fraction()))
        positive, negative = support
        score = (positive - negative) / (2 + positive + negative)
        classification = "observing"
        if counts[0] >= 2 and original[0] >= 2 and score >= Fraction(1, 3):
            classification = "preference"
        if counts[1] >= 2 and original[1] >= 2 and score <= Fraction(-1, 3):
            classification = "soft_avoid"
        entries.append({"subject": subject, "scope": dict(zip(("medium", "context"), scope)),
                        "classification": classification, "score": str(score), "positive_works": counts[0],
                        "negative_works": counts[1], "positive_support": str(positive), "negative_support": str(negative),
                        "last_seen": max(vote["observed_on"] for vote, _ in votes)})
    entries.sort(key=lambda entry: (entry["subject"], scope_key(entry["scope"])))
    entries.sort(key=lambda entry: (abs(Fraction(entry["score"])), entry["last_seen"]), reverse=True)
    return entries, exploration


def matches_scope(entry, args):
    medium, context = scope_key(entry["scope"])
    return medium in ("*", args.medium) and context in ("*", args.context)


def ranked_entries(entries, args=None):
    if args:
        entries = [entry for entry in entries if matches_scope(entry, args)]
        entries.sort(key=lambda entry: tuple(part != "*" for part in scope_key(entry["scope"])), reverse=True)
        seen = set()
    counts = defaultdict(int)
    for entry in entries:
        if args:
            subject = entry["subject"]
            if subject in seen:
                continue
            seen.add(subject)
        if entry["classification"] == "observing":
            continue
        dimension = entry["subject"].split("/")[0]
        bucket = "soft_avoid" if entry["classification"] == "soft_avoid" else dimension
        limit = 6 if bucket in ("style", "soft_avoid") else 2
        if counts[bucket] < limit:
            counts[bucket] += 1
            yield entry


def projected(records, as_of):
    works, rules, series = snapshot(records, as_of)
    entries, exploration = distill(works, as_of)
    meta = {"as_of": as_of.isoformat(), "algorithm_version": 1, "schema_version": 3, "log_digest": digest(records)}
    active = {key: payload for key, payload in rules.items() if payload["active"]}
    return works, active, series, entries, exploration, meta


def write_views(root, state):
    works, rules, series, entries, exploration, meta = state
    files = {
        "taste-profile.json": {**meta, "hard_avoid": rules, "preferences": list(ranked_entries(entries)), "exploration": exploration},
        "portfolio-index.json": {**meta, "works": {key: index_work(work) for key, work in works.items()}},
    }
    folder = root / "series"
    folder.mkdir(exist_ok=True)
    files.update({f"series/{key}.json": {**meta, "series_id": key, **spec} for key, spec in series.items()})
    for name, payload in files.items():
        atomic_write(root / name, canonical(payload) + "\n")


def index_work(work):
    fields = ("title", "aliases", "medium", "context", "origin", "nda", "date", "series",
              "style_keys", "dimensions", "clips", "assets", "thumbnail", "audio_note")
    return {field: work[field] for field in fields if field in work}


def work_summary(key, work, dimensions, projects_root, clip_id=None, at_ms=None):
    if work["nda"]:
        return {"work_id": key}
    result = {"work_id": key, "title": work["title"], "origin": work["origin"],
              "dimensions": {dim: detail for dim, detail in work.get("dimensions", {}).items() if not dimensions or dim in dimensions}}
    clips = []
    for clip in work.get("clips", []):
        if clip_id and clip["clip_id"] != clip_id:
            continue
        if at_ms is not None and not clip["start_ms"] <= at_ms < clip["end_ms"]:
            continue
        if dimensions and not set(clip["dimensions"]).intersection(dimensions):
            continue
        asset = work["assets"][clip["asset_ref"]]
        playable = bool(projects_root and (projects_root / asset["path"]).is_file())
        clips.append({**clip, "available": playable, **({"relative_path": asset["path"]} if playable else {})})
    result["clips"] = sorted(clips, key=lambda clip: (clip["start_ms"], clip["clip_id"]))
    result["clip_status"] = "recorded" if clips else "missing"
    return result


def estimate(value):
    serialized = canonical(value)
    return (sum(1 if char.isascii() else 4 for char in serialized) + 3) // 4


def within_budget(result):
    result["estimated_tokens"] = 0
    while estimate(result) != result["estimated_tokens"]:
        result["estimated_tokens"] = estimate(result)
    return result["estimated_tokens"] <= 1200


def query(state, args, projects_root):
    works, rules, series, entries, exploration, _ = state
    dimensions = set(args.dimensions or [])
    phrase = (args.ref_query or "").strip().casefold()
    require(not (args.clip_id or args.at_ms is not None) or (args.work_id or phrase), "片段定位须指定作品或别名")
    exact = [key for key, work in works.items() if phrase and phrase in {key, work["title"].casefold(), *(value.casefold() for value in work.get("aliases", []))}]
    if args.work_id:
        exact = [args.work_id] if args.work_id in works else []
    if len(exact) > 1:
        exact = [key for key in exact if not works[key]["nda"] and works[key]["origin"] != "client_forced"]
        ambiguous = True
    else:
        ambiguous = False
    references = [work_summary(key, works[key], dimensions, projects_root, args.clip_id, args.at_ms) for key in exact]
    spec = series.get(args.series)
    series_result = None
    if spec is not None:
        series_result = {"series_id": args.series, "strictness": spec["strictness"],
                         "locked_dimensions": {dim: value for dim, value in spec["locked_dimensions"].items() if not dimensions or dim in dimensions},
                         "variable_slots": {slot: value for slot, value in spec.get("variable_slots", {}).items()
                                            if not dimensions or slot.split(".")[0] in dimensions}}
    hard = [dict(payload, rule_id=key) for key, payload in rules.items() if matches_scope(payload, args)
            and (not dimensions or not payload.get("dimension") or payload["dimension"] in dimensions)]
    result = {"status": "ok", "series": series_result, "references": references, "hard_avoid": hard,
              "reference_status": "ambiguous" if ambiguous else "found" if exact else "unresolved" if phrase or args.work_id else "unspecified",
              "series_status": "found" if spec else "unresolved" if args.series else "unspecified",
              "preferences": [], "suggestions": [], "truncated": False}
    if not within_budget(result):
        conflict = {"status": "budget_conflict", "categories": [key for key in ("references", "series", "hard_avoid") if result[key]], "truncated": True}
        within_budget(conflict)
        return conflict
    candidates = []
    for key, work in works.items():
        if key in exact or work["origin"] == "client_forced" or work["nda"] or work["medium"] != args.medium:
            continue
        relevant_dims = set(work.get("dimensions", {}))
        for clip in work.get("clips", []):
            relevant_dims.update(clip["dimensions"])
        hits = len(dimensions & relevant_dims)
        search = " ".join([work["title"], *work.get("aliases", []), *work.get("dimensions", {}).values()]).casefold()
        if (not phrase or phrase in search) and (not dimensions or hits):
            candidates.append((-hits, -(args.context is not None and work.get("context") == args.context),
                               -day(work["date"]).toordinal(), key))
    applicable = [entry for entry in entries if not dimensions or entry["subject"].split("/")[0] in dimensions]
    result["preferences"] = list(ranked_entries(applicable, args))
    result["suggestions"] = [work_summary(key, works[key], dimensions, projects_root) for _, _, _, key in sorted(candidates)[:3]]
    recent = sorted((work["date"], key) for key, work in works.items() if not work["nda"] and work["origin"] != "client_forced")
    result["recent_styles"] = [works[key].get("style_keys", []) for _, key in reversed(recent[-3:])]
    result["exploration"] = exploration
    while not within_budget(result):
        result["truncated"] = True
        for field in ("suggestions", "preferences", "recent_styles"):
            if result[field]:
                result[field].pop()
                break
        else:
            for field in ("recent_styles", "exploration"):
                result.pop(field, None)
            within_budget(result)
            break
    return result


def make_batch(args, as_of, records, styles):
    drafts = []
    if args.work:
        work = read_json(args.work)
        drafts.append({"id": "work", "kind": "work_final", "key": work.pop("work_id"), "payload": work})
    if args.delta:
        drafts.extend(read_log(args.delta))
    require(drafts, "ingest 须提供 --work 或 --delta")
    ids = [draft["id"] for draft in drafts]
    require(len(set(ids)) == len(ids) and set(args.exclude) <= set(ids), "草稿 ID 重复或排除项不存在")
    latest = {(record["kind"], record["key"]): record for record in records}
    selected = set()
    batch = []
    for draft in drafts:
        if draft["id"] in args.exclude:
            continue
        kind, key = draft["kind"], draft["key"]
        payload = draft["payload"]
        if kind == "work_final" and args.origin:
            payload = {**payload, "origin": args.origin}
        if args.origin == "client_forced":
            if kind != "work_final":
                continue
        if kind == "work_final" and payload["origin"] == "client_forced":
            payload = {name: value for name, value in payload.items() if name not in ("votes", "exploration")}
        identity = kind, key
        require(identity not in selected, f"{identity} 有多个最终草稿，请先合并")
        selected.add(identity)
        previous = latest.get(identity)
        record = normalize_record({"kind": kind, "key": key, "payload": payload,
                                   "rev": previous["rev"] + 1 if previous else 1, "confirmed_on": as_of.isoformat(),
                                   "prev_digest": digest(previous) if previous else None}, styles)
        if previous is None or canonical(previous["payload"]) != canonical(record["payload"]):
            batch.append(record)
    return batch, sorted(selected)


def ingest(root, args, as_of, styles):
    def transact():
        current = load_records(read_log(root / LOG), styles)
        batch, selected = make_batch(args, as_of, current, styles)
        combined = load_records(current + batch, styles)
        state = projected(combined, as_of)
        before = projected(current, as_of)
        baseline = digest({"current": current, "batch": batch, "selected": selected, "date": as_of.isoformat()})
        result = {"status": "preview", "baseline": baseline, "changes": batch,
                  "profile_before": before[3], "profile_after": state[3]}
        if args.apply:
            require(args.baseline, "请先预览，再传入 --baseline")
            if not batch:
                return {"status": "unchanged", "selected": selected}
            if args.baseline != baseline:
                return {**result, "status": "stale_preview"}
            atomic_write(root / LOG, "".join(canonical(record) + "\n" for record in combined))
            write_views(root, state)
            return {"status": "applied", "changes": len(batch)}
        return result

    if args.apply:
        with write_lock(root):
            return transact()
    return transact()


def init(root, args, as_of):
    require(args.memory_dir, "init 须显式指定 --memory-dir")
    require(not root.exists() or root.is_dir() and not any(root.iterdir()), "初始化目录须为空")
    if not args.apply:
        return {"status": "preview", "directory": str(root)}
    root.mkdir(parents=True, exist_ok=True)
    with (root / LOG).open("x", encoding="utf-8"):
        pass
    (root / "thumbs").mkdir()
    atomic_write(root / ".gitignore", ".write.lock\n.projects-root.local\n*.aep\n*.aepx\n*.prproj\n*.mp4\n*.mov\n*.mkv\n*.wav\n*.psd\n")
    atomic_write(root / ".gitattributes", "feedback-log.jsonl merge=union\n")
    atomic_write(root / "README.md", "# 私有设计记忆\n\n确认日志是事实来源。派生文件可通过 distill --rebuild --apply 重建。"
                 "个人资料仅在明确确认后写入。query 输出可能进入模型上下文。远端同步由用户决定。\n")
    write_views(root, projected([], as_of))
    return {"status": "initialized", "directory": str(root)}


def cache_issues(root, records, today):
    profile_path = root / "taste-profile.json"
    if not profile_path.is_file():
        return ["taste-profile.json"]
    cached_on = day(read_json(profile_path)["as_of"])
    if cached_on > today:
        return ["taste-profile.json"]
    works, rules, series, entries, exploration, meta = projected(records, cached_on)
    expected = {
        "taste-profile.json": {**meta, "hard_avoid": rules, "preferences": list(ranked_entries(entries)), "exploration": exploration},
        "portfolio-index.json": {**meta, "works": {key: index_work(work) for key, work in works.items()}},
        **{f"series/{key}.json": {**meta, "series_id": key, **spec} for key, spec in series.items()},
    }
    return [name for name, value in expected.items() if not (root / name).is_file() or read_json(root / name) != value]


def local_projects_root(root):
    configured = os.environ.get("PROJECTS_ROOT")
    local_file = root / ".projects-root.local"
    if not configured and local_file.is_file():
        configured = local_file.read_text(encoding="utf-8-sig").strip()
    return Path(configured).expanduser() if configured else None


def public_issues(root):
    patterns = re.compile(r"(?:[a-z]:[\\/]|/)(?:[^\s`<>]+[\\/])design-memory(?:[\\/]|\b)|github\.com[/:][\w.-]+/design-memory(?:[.\s/`)]|$)", re.I)
    return [f"{path.relative_to(root)}:{index}" for path in sorted(root.rglob("*"))
            if path.suffix.lower() in {".md", ".txt", ".json", ".jsonl"} and not {".git", "node_modules"}.intersection(path.relative_to(root).parts)
            for index, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1)
            if patterns.search(line)]


def parser():
    cli = argparse.ArgumentParser(description="查询与维护本地设计记忆")
    cli.add_argument("--memory-dir")
    commands = cli.add_subparsers(dest="command", required=True)
    for name in ("resolve", "init", "query", "ingest", "distill", "lint"):
        sub = commands.add_parser(name)
        sub.add_argument("--memory-dir", default=argparse.SUPPRESS)
        if name in ("init", "ingest", "distill"):
            mode = sub.add_mutually_exclusive_group()
            mode.add_argument("--apply", action="store_true")
            mode.add_argument("--dry-run", action="store_true")
        if name == "query":
            sub.add_argument("--medium", choices=MEDIA, required=True)
            sub.add_argument("--context", choices=CONTEXTS)
            for option in ("series", "ref-query", "work-id", "clip-id"):
                sub.add_argument("--" + option)
            sub.add_argument("--dimensions", nargs="+", choices=DIMENSIONS)
            sub.add_argument("--at-ms", type=int)
        if name == "ingest":
            sub.add_argument("--work", type=Path)
            sub.add_argument("--delta", type=Path)
            sub.add_argument("--exclude", action="append", default=[])
            sub.add_argument("--origin", choices=WEIGHTS)
            sub.add_argument("--baseline")
        if name == "distill":
            sub.add_argument("--as-of", type=day)
            sub.add_argument("--rebuild", action="store_true")
        if name == "lint":
            sub.add_argument("--public", type=Path)
    return cli


def execute(args):
    root = configured_root(args.memory_dir)
    today = date.today()
    if args.command == "lint" and args.public:
        require(args.public.is_dir(), "公开库扫描目录不存在")
        issues = public_issues(args.public)
        return {"status": "invalid" if issues else "ok", "issues": issues}
    if args.command == "init":
        return init(root, args, today)
    if not (root / LOG).is_file():
        require(not (root / "taste-profile.json").exists() and not (root / LOG).exists(), "私库缺少有效确认日志；请检查数据版本或路径")
        require(args.command in ("query", "resolve"), "指定私库未初始化")
        result = {"status": "absent", "fallback": "public_only"}
        if args.command == "query":
            within_budget(result)
        return result
    styles = {entry["key"] for entry in read_json(KB / "data/style-relations.json")["entries"]}
    if args.command == "ingest":
        return ingest(root, args, today, styles)
    as_of = (args.as_of or today) if args.command == "distill" else today
    if args.command == "distill" and args.apply:
        require(as_of == today, "历史重放只允许预览")
        with write_lock(root):
            records = load_records(read_log(root / LOG), styles)
            state = projected(records, as_of)
            write_views(root, state)
        return {"status": "rebuilt", "as_of": as_of.isoformat(), "profile": state[3]}
    records = load_records(read_log(root / LOG), styles)
    state = projected(records, as_of)
    if args.command == "query":
        require(args.at_ms is None or args.at_ms >= 0, "--at-ms 不能为负")
        return query(state, args, local_projects_root(root))
    if args.command == "distill":
        return {"status": "preview", **state[5], "profile": state[3], "hard_avoid": state[1], "exploration": state[4]}
    if args.command == "lint":
        issues = cache_issues(root, records, today)
        for work in state[0].values():
            if work.get("thumbnail"):
                thumbnail = root / work["thumbnail"]
                if not thumbnail.is_file() or thumbnail.stat().st_size > 80 * 1024:
                    issues.append(work["thumbnail"])
        return {"status": "invalid" if issues else "ok", "stale_views": issues}
    return {"status": "ok", "directory": str(root), "records": len(records)}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = parser().parse_args()
    try:
        result = execute(args)
        print(canonical(result))
        return int(result["status"] in ("invalid", "stale_preview"))
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        print(canonical({"status": "error", "detail": str(exc)}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
