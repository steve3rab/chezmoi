import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import app


class TitanAppTests(unittest.TestCase):
    def test_safe_name_removes_path_characters(self):
        self.assertEqual(app.safe_name("../../Kaïro !!!"), "Kairo")

    def test_prompt_contains_character_identity(self):
        prompt = app.build_prompt("Kaïro", "anime", "stance", "")
        self.assertIn("foudre céleste bleue", prompt)
        self.assertIn("Éclair du Néant", prompt)

    def test_character_lock_fingerprint_is_stable(self):
        first = app.canonical_fingerprint("Kaïro")
        second = app.canonical_fingerprint("Kaïro")
        self.assertEqual(first, second)
        self.assertEqual(len(first), 64)

    def test_prompt_contains_continuity_lock(self):
        prompt = app.build_prompt("Varkhan", "anime", "stance", "")
        self.assertIn("CHARACTER CONTINUITY LOCK", prompt)
        self.assertIn("casque Skull Devil", prompt)

    def test_negative_prompt_blocks_cross_character_traits(self):
        self.assertIn("red hair", app.build_negative_prompt("Kaïro"))
        self.assertIn("blue eyes", app.build_negative_prompt("Varkhan"))

    def test_unknown_character_is_rejected(self):
        with self.assertRaises(Exception):
            app.build_prompt("../unknown", "anime", "stance", "")

    def test_prompt_rejects_empty_required_fields(self):
        with self.assertRaises(Exception):
            app.build_prompt("Kaïro", "", "stance", "")

    def test_comfy_url_validation(self):
        with patch.dict("os.environ", {"TITAN_COMFYUI_URL": "http://127.0.0.1:8188"}):
            self.assertEqual(app.comfy_url(), "http://127.0.0.1:8188")
        with patch.dict("os.environ", {"TITAN_COMFYUI_URL": "file:///etc/passwd"}):
            with self.assertRaises(ValueError):
                app.comfy_url()

    def test_storyboard_has_six_scenes_and_is_saved(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(app, "OUTPUT_DIR", Path(tmp)):
            text, path = app.create_storyboard()
            self.assertEqual(text.count("SCÈNE "), 6)
            self.assertTrue(Path(path).is_file())
            self.assertIn("La confrontation", Path(path).read_text(encoding="utf-8"))

    def test_character_json_is_valid_and_versioned(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(app, "OUTPUT_DIR", Path(tmp)):
            path = app.save_character_json("Varkhan", "anime", "stance", "")
            data = json.loads(Path(path).read_text(encoding="utf-8"))
            self.assertEqual(data["schema_version"], 1)
            self.assertEqual(data["ultimate"], "Annihilation Écarlate")


if __name__ == "__main__":
    unittest.main()
