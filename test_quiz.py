import sys
sys.stdout.reconfigure(encoding="utf-8")

import unittest
from collections import Counter

from quiz import DATA, LEVELS, ROLES, assemble, load_questions, read


class QuizTests(unittest.TestCase):
    def test_sources(self):
        source = read(DATA / "DoseMaster_DataSet_v3.0.json")
        records = [q for role in ROLES for q in source[role]]
        ids = {q["id"] for q in records}
        self.assertEqual(len(ids), len(records))
        for q in records:
            self.assertIn(q["perfil"], q["perfis"])
            self.assertIn(q["dificuldade"], LEVELS)
            self.assertIn(q["correta"], range(4))
            self.assertEqual(len(q["opcoes"]), 4)
            self.assertTrue(q["pergunta"] and q["explicacao"] and all(q["opcoes"]))
        for path in (DATA / "i18n").glob("questoes.*.json"):
            items = read(path)["questoes"]
            self.assertLessEqual(set(items), ids)
            for item in items.values():
                self.assertEqual(set(item["opcoes"]), set("0123"))
                self.assertTrue(item["pergunta"] and item["explicacao"])
                self.assertTrue(all(item["opcoes"].values()))

    def test_choices_and_translations(self):
        for locale in read(DATA / "notices.json"):
            pool = load_questions(locale, "medico")
            original = {q["id"]: q for q in pool}
            batch = assemble(pool, len(pool), 18)
            self.assertEqual(len({q["id"] for q in batch}), len(pool))
            for q in batch:
                old = original[q["id"]]
                self.assertEqual(q["opcoes"][q["correta"]], old["opcoes"][old["correta"]])
                self.assertCountEqual(q["opcoes"], old["opcoes"])

    def test_balance(self):
        for role in ROLES:
            pool = load_questions("pt-BR", role)
            for n in (1, 7, 12, 23):
                quiz = assemble(pool, n, 9)
                self.assertTrue(all(role in q["perfis"] for q in quiz))
                self.assertEqual(quiz, assemble(pool, n, 9))
                for field, keys in [("dificuldade", LEVELS), ("correta", range(4))]:
                    counts = Counter(q[field] for q in quiz)
                    totals = [counts[k] for k in keys]
                    self.assertLessEqual(max(totals) - min(totals), 1)

    def test_no_silent_fallback(self):
        with self.assertRaises(ValueError):
            assemble([], 1)
        with self.assertRaises(ValueError):
            assemble([{}], 0)
        with self.assertRaises(ValueError):
            load_questions("unknown", "medico")
        source = read(DATA / "i18n" / "questoes.en.json")["questoes"]
        for q in load_questions("en", "medico"):
            original = source[q["id"]]
            self.assertEqual(q["pergunta"], original["pergunta"])
            self.assertEqual(q["opcoes"], [original["opcoes"][str(i)] for i in range(4)])


if __name__ == "__main__":
    unittest.main()
