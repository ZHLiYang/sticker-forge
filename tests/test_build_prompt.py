import copy
import json
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_prompt as bp  # noqa: E402
import validate_presets as vp  # noqa: E402

PRESETS = bp.load_presets()


def run_cli(*args):
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts/build_prompt.py"), *args],
        capture_output=True, text=True)


class TestLibrary(unittest.TestCase):
    def test_preset_count(self):
        self.assertEqual(len(PRESETS), 131)

    def test_unique_ids(self):
        ids = [p["id"] for p in PRESETS]
        self.assertEqual(len(ids), len(set(ids)))

    def test_all_valid(self):
        self.assertEqual(vp.validate(PRESETS), [])

    def test_tested_honestly_empty(self):
        self.assertTrue(all(p["tested"] == [] for p in PRESETS))

    def test_type_coverage(self):
        types = {p["character_type"] for p in PRESETS}
        self.assertEqual(types, {"animal", "person", "food", "object"})

    def test_expression_set_coverage(self):
        sets = {p["expression_set"] for p in PRESETS}
        self.assertEqual(sets, set(bp.EXPRESSION_SETS))


class TestExpressionSets(unittest.TestCase):
    def test_each_set_has_16(self):
        for name, exprs in bp.EXPRESSION_SETS.items():
            self.assertEqual(len(exprs), 16, name)

    def test_unique_keys_per_set(self):
        for name, exprs in bp.EXPRESSION_SETS.items():
            keys = [e["key"] for e in exprs]
            self.assertEqual(len(keys), len(set(keys)), name)

    def test_bilingual_text_present(self):
        for exprs in bp.EXPRESSION_SETS.values():
            for e in exprs:
                self.assertTrue(e["text_zh"] and e["text_en"] and e["pose"])


class TestBuildPack(unittest.TestCase):
    def setUp(self):
        self.preset = bp.find_preset(PRESETS, "mochi-cat")

    def test_find_preset(self):
        self.assertIsNotNone(self.preset)
        self.assertIsNone(bp.find_preset(PRESETS, "no-such-preset"))

    def test_pack_size_matches_set(self):
        pack = bp.build_pack(self.preset)
        self.assertEqual(pack["sticker_count"], 16)
        self.assertEqual(len(pack["stickers"]), 16)

    def test_anchor_in_every_prompt(self):
        pack = bp.build_pack(self.preset)
        for s in pack["stickers"]:
            self.assertIn(self.preset["appearance"], s["prompt"])
            self.assertIn("transparent background", s["prompt"])
            self.assertIn("white sticker outline", s["prompt"])

    def test_prompts_differ_per_expression(self):
        pack = bp.build_pack(self.preset)
        prompts = [s["prompt"] for s in pack["stickers"]]
        self.assertEqual(len(prompts), len(set(prompts)))

    def test_bilingual_text_in_prompt(self):
        pack = bp.build_pack(self.preset)
        self.assertIn("你好呀 / Hi there!", pack["stickers"][0]["prompt"])

    def test_zh_only_text(self):
        preset = bp.find_preset(PRESETS, "study-bunny")
        pack = bp.build_pack(preset)
        self.assertIn('"你好呀"', pack["stickers"][0]["prompt"])
        self.assertNotIn("Hi there", pack["stickers"][0]["prompt"])

    def test_en_only_text(self):
        preset = bp.find_preset(PRESETS, "pirate-parrot")
        pack = bp.build_pack(preset)
        self.assertIn('"Hi there!"', pack["stickers"][0]["prompt"])

    def test_platform_attached(self):
        pack = bp.build_pack(self.preset, platform="telegram")
        self.assertEqual(pack["platform"]["name"], "Telegram")
        self.assertIn("512", pack["platform"]["canvas"])

    def test_no_platform_by_default(self):
        self.assertNotIn("platform", bp.build_pack(self.preset))

    def test_deterministic(self):
        self.assertEqual(bp.build_pack(self.preset), bp.build_pack(self.preset))

    def test_every_preset_builds(self):
        for p in PRESETS:
            pack = bp.build_pack(p, platform="line")
            self.assertEqual(pack["sticker_count"], 16, p["id"])


class TestSearch(unittest.TestCase):
    def test_search_en(self):
        hits = bp.search_presets(PRESETS, "cat")
        self.assertGreaterEqual(len(hits), 4)

    def test_search_zh(self):
        hits = bp.search_presets(PRESETS, "猫")
        self.assertGreaterEqual(len(hits), 4)

    def test_search_case_insensitive(self):
        self.assertEqual(bp.search_presets(PRESETS, "CAT"),
                         bp.search_presets(PRESETS, "cat"))

    def test_search_no_match(self):
        self.assertEqual(bp.search_presets(PRESETS, "zzzz"), [])


class TestValidation(unittest.TestCase):
    def broken(self, **changes):
        p = copy.deepcopy(PRESETS[0])
        p.update(changes)
        return [p]

    def test_missing_field(self):
        p = copy.deepcopy(PRESETS[0])
        del p["appearance"]
        self.assertTrue(vp.validate([p]))

    def test_bad_type(self):
        self.assertTrue(vp.validate(self.broken(character_type="robot")))

    def test_bad_expression_set(self):
        self.assertTrue(vp.validate(self.broken(expression_set="nope16")))

    def test_empty_palette(self):
        self.assertTrue(vp.validate(self.broken(palette=[])))

    def test_fabricated_tested_rejected(self):
        self.assertTrue(vp.validate(self.broken(tested=[{"image": "x.png"}])))

    def test_real_tested_accepted(self):
        ok = self.broken(tested=[{"model": "m", "seed": 1}])
        self.assertEqual(vp.validate(ok), [])

    def test_duplicate_id(self):
        self.assertTrue(vp.validate([PRESETS[0], PRESETS[0]]))


class TestCLI(unittest.TestCase):
    def test_list(self):
        r = run_cli("--list")
        self.assertEqual(r.returncode, 0)
        self.assertIn("131 preset(s)", r.stdout)

    def test_list_type_filter(self):
        r = run_cli("--list", "--type", "food")
        self.assertEqual(r.returncode, 0)
        self.assertIn("milk-tea-cup", r.stdout)
        self.assertNotIn("mochi-cat", r.stdout)

    def test_list_bad_type(self):
        r = run_cli("--list", "--type", "robot")
        self.assertEqual(r.returncode, 1)

    def test_preset_text(self):
        r = run_cli("--preset", "mochi-cat", "--platform", "whatsapp")
        self.assertEqual(r.returncode, 0)
        self.assertIn("WhatsApp", r.stdout)
        self.assertIn("16 stickers", r.stdout)

    def test_preset_json(self):
        r = run_cli("--preset", "mochi-cat", "--format", "json")
        data = json.loads(r.stdout)
        self.assertEqual(data["preset"], "mochi-cat")
        self.assertEqual(len(data["stickers"]), 16)

    def test_unknown_preset(self):
        self.assertEqual(run_cli("--preset", "nope").returncode, 1)

    def test_random_seeded_reproducible(self):
        a = run_cli("--random", "--seed", "42", "--format", "json")
        b = run_cli("--random", "--seed", "42", "--format", "json")
        self.assertEqual(a.stdout, b.stdout)
        self.assertEqual(a.returncode, 0)

    def test_search_cli(self):
        r = run_cli("--search", "企鹅")
        self.assertEqual(r.returncode, 0)
        self.assertIn("dev-penguin", r.stdout)

    def test_search_no_match_cli(self):
        self.assertEqual(run_cli("--search", "zzzz").returncode, 1)


if __name__ == "__main__":
    unittest.main()
