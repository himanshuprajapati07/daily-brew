"""Build results/comparison.json and comparison.md from saved runs: python compare.py"""
import sys

from brewbuddy.assistant import MODES
from brewbuddy.config import DATA, RESULTS, read_json, write_json


def cost_per_1000(avg_input, avg_output, price):
    """USD for 1,000 questions; prices are USD per 1M tokens."""
    return (avg_input * price["input_per_million"] + avg_output * price["output_per_million"]) / 1_000_000 * 1000


def summarize(rows, price, usd_to_inr):
    count = len(rows)
    avg_in = sum(r["input_tokens"] for r in rows) / count
    avg_out = sum(r["output_tokens"] for r in rows) / count
    graded = [r for r in rows if r["grade"]]
    return {
        "questions": count,
        "avg_input_tokens": round(avg_in, 1),
        "avg_output_tokens": round(avg_out, 1),
        "avg_latency_seconds": round(sum(r["latency_seconds"] for r in rows) / count, 3),
        "cost_per_1000_usd": round(cost_per_1000(avg_in, avg_out, price), 4),
        "cost_per_1000_inr": round(cost_per_1000(avg_in, avg_out, price) * usd_to_inr, 2),
        "graded": len(graded),
        "good": sum(r["grade"] == "GOOD" for r in graded),
    }


def compare(results_dir=RESULTS):
    runs = {}
    for mode in MODES:
        path = results_dir / f"{mode}.json"
        if not path.exists():
            raise ValueError(f"PENDING: {path.name} missing. Run evaluate.py first.")
        runs[mode] = read_json(path)
        if not runs[mode]["complete"]:
            raise ValueError(f"PENDING: {path.name} is incomplete. Rerun evaluate.py --mode {mode}.")
    base, opt = (runs[m]["results"] for m in MODES)
    if [r["question"] for r in base] != [r["question"] for r in opt]:
        raise ValueError("Runs used different questions; rerun both.")
    models = {r["model"] for r in base + opt}
    if len(models) != 1:
        raise ValueError(f"Runs used different models {models}; rerun both.")
    model = models.pop()
    all_pricing = read_json(DATA / "pricing.json")
    pricing, usd_to_inr = all_pricing["models"], all_pricing["usd_to_inr"]
    if model not in pricing:
        raise ValueError(f"Add pricing for {model} to data/pricing.json.")
    summary = {"model": model, "price": pricing[model], "usd_to_inr": usd_to_inr,
               **{m: summarize(runs[m]["results"], pricing[model], usd_to_inr) for m in MODES}}
    write_json(results_dir / "comparison.json", summary)

    price = pricing[model]
    lines = [f"Model: {model}. Price per 1M tokens: ${price['input_per_million']} input, ${price['output_per_million']} output. "
             f"Rate: 1 USD = {usd_to_inr} INR.", "", "| Metric | Baseline | Optimized |", "|---|---|---|"]
    rows = [("Average input tokens", "avg_input_tokens"), ("Average output tokens", "avg_output_tokens"),
            ("Average latency (s)", "avg_latency_seconds"), ("Cost per 1,000 questions (USD)", "cost_per_1000_usd"),
            ("Cost per 1,000 questions (INR)", "cost_per_1000_inr")]
    for label, key in rows:
        lines.append(f"| {label} | {summary['baseline'][key]} | {summary['optimized'][key]} |")
    good = [f"{summary[m]['good']}/{summary[m]['questions']}" if summary[m]["graded"] == summary[m]["questions"]
            else f"not fully graded ({summary[m]['graded']}/{summary[m]['questions']})" for m in MODES]
    lines.append(f"| Good answers | {good[0]} | {good[1]} |")
    (results_dir / "comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return summary


if __name__ == "__main__":
    try:
        compare()
    except ValueError as error:
        sys.exit(str(error))
    print((RESULTS / "comparison.md").read_text(encoding="utf-8"))
