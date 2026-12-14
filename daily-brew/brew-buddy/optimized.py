"""Optimized Brew Buddy: only the 2-3 most relevant knowledge-base entries are sent.

Usage: python optimized.py "How long does cold brew last?"
"""
import sys

from baseline import load_knowledge
from brewbuddy import llm
from brewbuddy.prompts import system_prompt, user_prompt
from brewbuddy.retrieval import retrieve


def answer(question):
    entries = retrieve(question, load_knowledge())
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
    print(f"[optimized entries={len(r['context_ids'])} in={r['input_tokens']} out={r['output_tokens']} {r['latency_seconds']}s]")
