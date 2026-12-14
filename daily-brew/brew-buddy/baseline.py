"""Baseline Brew Buddy (the assignment's naive approach): the WHOLE knowledge base
is sent to the LLM with every question. Do not replace this with retrieval.

Usage: python baseline.py "How long does cold brew last?"
"""
import sys

from brewbuddy import llm
from brewbuddy.config import KB_DIR, read_json
from brewbuddy.prompts import system_prompt, user_prompt


def load_knowledge():
    return read_json(KB_DIR / "knowledge_base.json")


def answer(question):
    entries = load_knowledge()  # no filtering: every entry, every question
    result = llm.generate(system_prompt(), user_prompt(question, entries))
    result["context_ids"] = [e["id"] for e in entries]
    return result


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    try:
        r = answer(" ".join(sys.argv[1:]))
    except llm.LLMError as error:
        sys.exit(f"Error: {error}")
    print(r["answer"])
    print(f"[baseline entries={len(r['context_ids'])} in={r['input_tokens']} out={r['output_tokens']} {r['latency_seconds']}s]")
