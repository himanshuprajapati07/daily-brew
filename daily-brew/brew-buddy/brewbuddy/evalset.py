"""Loads the 15 evaluation questions and their expected-answer criteria."""
import re

from .config import EVAL_DIR


def load_questions():
    questions = [l.strip() for l in (EVAL_DIR / "questions.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    expected = {}
    pattern = re.compile(r"^- \*\*(Q\d+)\*\* \(([^)]*)\): (.+)$")
    for line in (EVAL_DIR / "expected.md").read_text(encoding="utf-8").splitlines():
        match = pattern.match(line)
        if match:
            expected[match.group(1)] = (match.group(2), match.group(3))
    rows = []
    for number, question in enumerate(questions, start=1):
        qid = f"Q{number:02d}"
        if qid not in expected:
            raise ValueError(f"eval/expected.md has no criterion for {qid}")
        group, criterion = expected[qid]
        category = group.split(",")[0].strip().lower()
        rows.append({"id": qid, "category": category, "question": question, "expected": criterion})
    if len(expected) != len(rows):
        raise ValueError("eval/expected.md and eval/questions.txt have different lengths")
    return rows
