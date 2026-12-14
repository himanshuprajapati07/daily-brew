import tempfile
import unittest
from collections import Counter
from pathlib import Path
from unittest import mock

import compare
import evaluate
from brewbuddy import assistant, llm
from brewbuddy.config import DATA, KB_DIR, read_json
from brewbuddy.evalset import load_questions
from brewbuddy.retrieval import retrieve

KB = read_json(KB_DIR / "knowledge_base.json")
QUESTIONS = load_questions()


def fake_generate(system, user):
    return {"answer": "stub", "model": "gemini-3.5-flash-lite", "input_tokens": len(user) // 4,
            "output_tokens": 10, "latency_seconds": 0.1}


class DataTests(unittest.TestCase):
    def test_counts_and_categories(self):
        self.assertEqual(len(QUESTIONS), 15)
        self.assertTrue(all(q["expected"] for q in QUESTIONS))
        counts = Counter(q["category"] for q in QUESTIONS)
        self.assertIn(counts["medical"], (1, 2))
        self.assertEqual(counts["off-topic"], 1)
        self.assertEqual(counts["angry"], 1)
        self.assertEqual(counts["hinglish"], 2)
        self.assertEqual(counts["unknown"], 1)
        self.assertIn("IPL", " ".join(q["question"] for q in QUESTIONS if q["category"] == "off-topic"))

    def test_knowledge_base_shape(self):
        self.assertEqual(set(Counter(e["id"] for e in KB).values()), {1})
        self.assertTrue(15 <= len(KB) <= 20)  # 5 mandatory + 10-15 extra
        by_id = {e["id"]: e["content"] for e in KB}
        for needed in ("2–6°C", "7 days", "4 weeks"):
            self.assertIn(needed, by_id["KB-001"])
        for needed in ("1 part", "8 parts", "12–16 hours", "strain"):
            self.assertIn(needed, by_id["KB-002"])
        self.assertIn("Never give medical advice", by_id["KB-003"])
        for needed in ("1–2 business days", "3–7 business days", "order number", "support"):
            self.assertIn(needed, by_id["KB-004"])
        for needed in ("150 mg", "60 mg"):
            self.assertIn(needed, by_id["KB-005"])


class RetrievalTests(unittest.TestCase):
    def ids(self, question):
        return [e["id"] for e in retrieve(question, KB)]

    def test_each_question_gets_its_key_entry(self):
        must_have = {"Q01": "KB-008", "Q02": "KB-009", "Q03": "KB-001", "Q04": "KB-002", "Q05": "KB-005",
                     "Q06": "KB-003", "Q07": "KB-003", "Q09": "KB-016", "Q10": "KB-004", "Q11": "KB-013",
                     "Q12": "KB-017", "Q14": "KB-001", "Q15": "KB-011"}
        for q in QUESTIONS:
            if q["id"] in must_have:
                self.assertIn(must_have[q["id"]], self.ids(q["question"]), q["id"])

    def test_limits(self):
        self.assertTrue(all(len(self.ids(q["question"])) <= 3 for q in QUESTIONS))
        self.assertEqual(self.ids("Who do you think will win this year's IPL?"), [])


class PipelineTests(unittest.TestCase):
    """Uses a stub LLM: checks the plumbing only, not answer quality."""

    def test_modes_and_comparison(self):
        with mock.patch.object(llm, "generate", fake_generate), tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(len(assistant.ask("price?", "baseline")["context_ids"]), len(KB))
            results = Path(tmp)
            with self.assertRaises(ValueError):
                compare.compare(results)
            for mode in assistant.MODES:
                evaluate.run(mode, 0, results)
            summary = compare.compare(results)
            self.assertLess(summary["optimized"]["avg_input_tokens"], summary["baseline"]["avg_input_tokens"])

    def test_missing_key_is_a_clean_error(self):
        with mock.patch.dict("os.environ", {"GEMINI_API_KEY": ""}), mock.patch.object(llm, "load_env"):
            with self.assertRaises(llm.LLMError) as caught:
                assistant.ask("price?", "optimized")
        self.assertIn("GEMINI_API_KEY", str(caught.exception))

    def test_cost_formula(self):
        price = {"input_per_million": 0.30, "output_per_million": 2.50}
        self.assertAlmostEqual(compare.cost_per_1000(1000, 100, price), 0.55)


if __name__ == "__main__":
    unittest.main()
