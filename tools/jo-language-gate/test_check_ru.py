"""Run: python -m unittest discover -s tools/jo-language-gate -v
The sample scene is built in a temporary folder; its sign-offs are test data, not real reviews."""
import tempfile
import unittest
from pathlib import Path

import check_ru

SCENE = {
    "script.md": "# Проба\n**Диас:** Пап, ты ведь учишь английскому?\n*(телефон звонит)*\n"
                 "**Джонатан:** Учу. А сегодня поговорим по-русски.\n",
    "visible_text.txt": "Телефон: Бабуля звонит\nВывеска: Аптека\n",
    "subtitles.srt": "1\n00:00:00,000 --> 00:00:02,000\nПап, ты ведь учишь английскому?\n\n"
                     "2\n00:00:02,000 --> 00:00:04,000\nУчу. А сегодня\nпоговорим по-русски\n",
    "titles.txt": "Серия 1\nПродолжение следует\n",
}
SCENE["animatic.md"] = SCENE["voice.md"] = SCENE["script.md"]


class Gate(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        for name, text in SCENE.items():
            self.put(name, text)

    def put(self, name, text):
        (self.folder / name).write_text(text, encoding="utf-8")

    def sign_all(self):
        for stage in check_ru.STAGES:
            check_ru.sign(self.folder, stage[0], "test")

    def status(self):
        return {letter: status for letter, _, status, _ in check_ru.run(self.folder)}

    def problems(self, letter):
        return " ".join(next(r[3] for r in check_ru.run(self.folder) if r[0] == letter))

    def test_russian_scene_waits_for_people_then_passes(self):
        self.assertEqual(self.status()["A"], "HOLD")
        self.assertNotIn("PASS", self.status().values())
        self.sign_all()
        self.assertEqual(set(self.status().values()), {"PASS"})

    def test_english_line_fails_and_blocks(self):
        self.put("script.md", SCENE["script.md"] + "**Диас:** I miss you, Gran.\n")
        self.assertEqual(self.status()["A"], "FAIL")
        self.assertNotIn("PASS", self.status().values())
        with self.assertRaises(SystemExit):
            check_ru.sign(self.folder, "A", "test")

    def test_line_without_speaker_cannot_slip_through(self):
        self.put("script.md", SCENE["script.md"] + "I miss you\n")
        self.assertEqual(self.status()["A"], "FAIL")

    def test_english_phone_screen_and_sign(self):
        for text in ("Телефон: Mum calling", "Вывеска: SALE"):
            self.put("visible_text.txt", text)
            self.assertEqual(self.status()["B"], "FAIL", text)

    def test_latin_letter_hidden_in_russian_word(self):
        self.put("titles.txt", "Сeрия 1")   # the second letter is Latin e
        self.assertIn("mixed into", self.problems("F"))

    def test_kazakh_word(self):
        self.put("subtitles.srt", SCENE["subtitles.srt"].replace("Учу.", "Жоқ."))
        self.assertIn("Kazakh", self.problems("F"))

    def test_extra_spoken_word(self):
        self.put("voice.md", SCENE["script.md"].replace("Учу.", "Ну учу."))
        self.assertIn("differs from the approved script", self.problems("D"))

    def test_changed_subtitle(self):
        self.put("subtitles.srt", SCENE["subtitles.srt"].replace("сегодня", "завтра"))
        self.assertEqual(self.status()["F"], "FAIL")

    def test_missing_file_never_passes(self):
        self.sign_all()
        (self.folder / "voice.md").unlink()
        self.assertEqual(self.status()["D"], "FAIL")
        self.assertEqual(self.status()["G"], "BLOCKED")

    def test_script_change_voids_sign_offs(self):
        self.sign_all()
        for name in ("script.md", "animatic.md", "voice.md", "subtitles.srt"):
            self.put(name, (self.folder / name).read_text(encoding="utf-8").replace("сегодня", "вечером"))
        self.assertEqual(self.status()["A"], "HOLD")


if __name__ == "__main__":
    unittest.main()
