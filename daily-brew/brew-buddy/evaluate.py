"""Run the 15 questions: python evaluate.py [--mode both] [--delay 5] [--budget-inr 200]

Raw results go to results/<mode>.json. An older complete run is first archived in
results/raw/ so no measurement is ever overwritten.
"""
import argparse
import sys
import time
from datetime import datetime, timezone

from brewbuddy.assistant import MODES, ask
from brewbuddy.config import DATA, RESULTS, model_name, read_json, write_json
from brewbuddy.evalset import load_questions
from brewbuddy.llm import LLMError


def cost_inr(tokens_in, tokens_out, pricing):
    return (tokens_in * pricing["input_per_million"] + tokens_out * pricing["output_per_million"]) / 1_000_000 * pricing["usd_to_inr"]


def archive_old_run(path):
    if path.exists():
        old = read_json(path)
        stamp = old.get("run_at", "unknown").replace(":", "-")
        write_json(path.parent / "raw" / f"{path.stem}-{stamp}.json", old)


def run(mode, delay, results_dir=RESULTS, budget_inr=200.0, spent_inr=0.0):
    """Returns the INR spent so far (estimate, from the model's price list)."""
    questions = load_questions()
    prices = read_json(DATA / "pricing.json")
    price = {**prices["models"].get(model_name(), {"input_per_million": 0, "output_per_million": 0}),
             "usd_to_inr": prices["usd_to_inr"]}
    path = results_dir / f"{mode}.json"
    archive_old_run(path)
    rows = []
    for question in questions:
        if spent_inr >= budget_inr:
            raise LLMError(f"Budget of Rs {budget_inr} reached; stopping.")
        result = ask(question["question"], mode)
        spent_inr += cost_inr(result["input_tokens"], result["output_tokens"], price)
        rows.append({**question, **result, "grade": None})
        print(f"{mode} {question['id']}: {result['input_tokens']} in, {result['output_tokens']} out, {result['latency_seconds']}s")
        # Saved after every question so a rate limit does not lose completed calls.
        write_json(path, {"mode": mode, "run_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                          "complete": len(rows) == len(questions), "results": rows})
        time.sleep(delay)
    return spent_inr


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=(*MODES, "both"), default="both")
    parser.add_argument("--delay", type=float, default=5, help="seconds between calls (free-tier limits)")
    parser.add_argument("--budget-inr", type=float, default=200.0, help="stop if estimated spend reaches this")
    args = parser.parse_args()
    spent = 0.0
    try:
        for mode in MODES if args.mode == "both" else (args.mode,):
            spent = run(mode, args.delay, budget_inr=args.budget_inr, spent_inr=spent)
    except LLMError as error:
        sys.exit(f"Stopped: {error}")
    print(f"Estimated spend: Rs {spent:.2f}")


if __name__ == "__main__":
    main()
