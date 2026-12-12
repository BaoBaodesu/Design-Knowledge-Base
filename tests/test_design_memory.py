import json
import os
from datetime import date, timedelta
from itertools import permutations
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CLI = Path(__file__).resolve().parents[1] / "scripts/design_memory.py"


class DesignMemoryTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.root = self.directory / "memory"
        self.drafts = self.directory / "draft.jsonl"
        self.run_cli("init", "--apply")

    def run_cli(self, *args, error=False, root=None):
        result = subprocess.run([sys.executable, str(CLI), "--memory-dir", str(root or self.root), *args],
                                capture_output=True, encoding="utf-8", env=os.environ.copy())
        self.assertEqual(result.returncode, int(error), result.stdout + result.stderr)
        return json.loads(result.stdout)

    def write_drafts(self, drafts):
        self.drafts.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in drafts), encoding="utf-8")

    def ingest(self, *drafts):
        self.write_drafts(drafts)
        args = ("ingest", "--delta", str(self.drafts))
        preview = self.run_cli(*args)
        result = self.run_cli(*args, "--apply", "--baseline", preview["baseline"])
        self.assertIn(result["status"], ("applied", "unchanged"))
        return preview

    def work(self, key, verdict="like", age=0, origin="personal"):
        observed = (date.today() - timedelta(days=age)).isoformat()
        return {"id": key, "kind": "work_final", "key": key, "payload": {
            "title": key, "medium": "video", "context": "explainer", "origin": origin, "nda": False,
            "date": observed, "dimensions": {"transition": "主体位置连续"}, "votes": [
                {"subject": "transition/card-push", "scope": {"medium": "video", "context": "explainer"},
                 "verdict": verdict, "reason": "推进时能跟住主体", "observed_on": observed}]}}

    def test_distillation_reference_examples(self):
        samples = [
            ([(0, "like", "personal")], "1/3", "observing"),
            ([(0, "like", "personal")] * 2, "1/2", "preference"),
            ([(0, "like", "client_aligned")] * 2, "1/3", "observing"),
            ([(0, "like", "personal")] + [(0, "like", "client_aligned")] * 2, "1/2", "preference"),
            ([(0, "like", "personal")] * 2 + [(0, "dislike", "personal")], "1/5", "observing"),
            ([(0, "dislike", "personal")] * 2, "-1/2", "soft_avoid"),
            ([(180, "like", "personal")] * 2, "1/3", "preference"),
            ([(181, "like", "personal")] * 2, "180/541", "observing"),
            ([(360, "like", "personal")] * 2 + [(0, "dislike", "personal")] * 3, "-7/17", "soft_avoid"),
            ([(0, "like", "personal"), (0, "like", "client_forced")], "1/3", "observing"),
        ]
        for index, (inputs, score, classification) in enumerate(samples):
            with self.subTest(index=index):
                drafts = []
                for number, (age, verdict, origin) in enumerate(inputs):
                    draft = self.work(f"case-{index}-{number}", verdict, age, origin)
                    draft["payload"]["votes"][0]["subject"] = f"transition/case-{index}"
                    drafts.append(draft)
                result = self.ingest(*drafts)
                entry = next(item for item in result["profile_after"] if item["subject"] == f"transition/case-{index}")
                self.assertEqual((entry["score"], entry["classification"]), (score, classification))

    def test_revision_replay_and_recovery(self):
        self.ingest(self.work("one"), self.work("two"))
        self.ingest(self.work("one", "dislike"))
        self.ingest(self.work("one"))
        expected = self.run_cli("distill")
        log = self.root / "feedback-log.jsonl"
        rows = log.read_text(encoding="utf-8").splitlines()
        for ordering in permutations(rows):
            log.write_text("\n".join([*ordering, ordering[0]]) + "\n", encoding="utf-8")
            self.assertEqual(self.run_cli("distill", "--rebuild"), expected)
        (self.root / "taste-profile.json").unlink()
        self.assertEqual(self.run_cli("query", "--medium", "video", "--context", "explainer")["preferences"][0]["score"], "1/2")
        stale = self.run_cli("lint", error=True)
        self.assertIn("taste-profile.json", stale["stale_views"])
        self.run_cli("distill", "--rebuild", "--apply")
        self.assertEqual(self.run_cli("lint")["status"], "ok")
        forced = self.work("one", origin="client_forced")
        self.assertEqual(self.ingest(forced)["profile_after"][0]["score"], "1/3")
        self.assertEqual(self.ingest(forced)["changes"], [])
        old_line = json.loads(rows[0])
        old_line["payload"]["title"] = "冲突"
        with log.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(old_line) + "\n")
        self.assertIn("冲突", self.run_cli("resolve", error=True)["detail"])

    def test_stale_preview_and_duplicate_ballot(self):
        self.write_drafts([self.work("one")])
        args = ("ingest", "--delta", str(self.drafts))
        preview = self.run_cli(*args)
        self.ingest(self.work("two"))
        self.write_drafts([self.work("one")])
        result = self.run_cli(*args, "--apply", "--baseline", preview["baseline"], error=True)
        self.assertEqual(result["status"], "stale_preview")
        duplicate = self.work("one")
        duplicate["payload"]["votes"] *= 2
        self.write_drafts([duplicate])
        self.assertIn("只能有一票", self.run_cli(*args, error=True)["detail"])

    def test_series_reference_privacy_and_budget(self):
        forced = self.work("launch", origin="client_forced")
        forced["payload"].update(aliases=["发布片"], assets={"cut": {"path": "examples/cut.mp4", "duration_ms": 10000}},
                                 clips=[{"clip_id": "push", "asset_ref": "cut", "start_ms": 3000, "end_ms": 5100,
                                         "dimensions": ["transition"], "reason": "同一主体贯穿切点"}])
        nda = self.work("nda")
        nda["payload"].update(nda=True, title="需要脱敏的作品", aliases=["内部版"])
        series = {"id": "series", "kind": "series_spec", "key": "column", "payload": {
            "strictness": "lock_skeleton", "locked_dimensions": {"layout": "专栏版式", "typography": "专栏字体"},
            "variable_slots": {"palette.bg": "深蓝"}}}
        self.ingest(forced, nda, self.work("ordinary"), series)
        cmd = ("query", "--medium", "video", "--context", "explainer")
        default = self.run_cli(*cmd)
        self.assertEqual([item["work_id"] for item in default["suggestions"]], ["ordinary"])
        self.assertEqual(self.run_cli(*cmd, "--ref-query", "发布")["references"], [])
        mixed = self.run_cli(*cmd, "--series", "column", "--ref-query", "发布片", "--at-ms", "3000")
        self.assertEqual(mixed["references"][0]["clips"][0]["clip_id"], "push")
        self.assertEqual(mixed["series"]["locked_dimensions"]["typography"], "专栏字体")
        self.assertEqual(self.run_cli(*cmd, "--ref-query", "内部版")["references"], [{"work_id": "nda"}])
        self.assertEqual(self.run_cli(*cmd, root=self.directory / "absent")["fallback"], "public_only")
        long = self.work("long")
        long["payload"]["dimensions"]["transition"] = "长" * 2000
        self.ingest(long)
        squeezed = self.run_cli(*cmd, "--series", "column", "--work-id", "launch")
        self.assertTrue(squeezed["truncated"])
        self.assertLessEqual(squeezed["estimated_tokens"], 1200)
        self.assertEqual(squeezed["references"], mixed["references"])
        self.assertEqual(self.run_cli(*cmd, "--work-id", "long")["status"], "budget_conflict")

    def test_scope_and_hard_rule(self):
        rule = {"id": "rule", "kind": "hard_rule", "key": "strobe", "payload": {
            "active": True, "rule": "禁用频闪", "scope": {"medium": "video", "context": "explainer"}, "dimension": "transition"}}
        self.ingest(rule)
        query = ("query", "--medium", "video", "--context")
        self.assertEqual(len(self.run_cli(*query, "explainer")["hard_avoid"]), 1)
        self.assertEqual(self.run_cli(*query, "game_ua")["hard_avoid"], [])
        rule["payload"]["active"] = False
        self.ingest(rule)
        self.assertEqual(self.run_cli(*query, "explainer")["hard_avoid"], [])


if __name__ == "__main__":
    unittest.main()
