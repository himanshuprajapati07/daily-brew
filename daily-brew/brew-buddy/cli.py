"""Chat with Brew Buddy: python cli.py [--mode baseline|optimized]"""
import argparse

from brewbuddy.assistant import MODES, ask
from brewbuddy.llm import LLMError


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES, default="optimized")
    mode = parser.parse_args().mode
    print(f"Brew Buddy ({mode}). Type 'exit' to quit.")
    while True:
        try:
            question = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if question.lower() in ("exit", "quit"):
            break
        if not question:
            continue
        try:
            r = ask(question, mode)
        except LLMError as error:
            print(f"Error: {error}")
            continue
        print(f"Brew Buddy: {r['answer']}")
        print(f"[entries={len(r['context_ids'])} in={r['input_tokens']} out={r['output_tokens']} {r['latency_seconds']}s]")


if __name__ == "__main__":
    main()
