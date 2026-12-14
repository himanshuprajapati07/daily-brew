"""Manually mark each saved answer GOOD or BAD: python grade.py"""
from brewbuddy.assistant import MODES
from brewbuddy.config import RESULTS, read_json, write_json


def main():
    for mode in MODES:
        path = RESULTS / f"{mode}.json"
        if not path.exists():
            print(f"{path.name} not found; run evaluate.py first.")
            continue
        data = read_json(path)
        for row in data["results"]:
            if row["grade"]:
                continue
            print(f"\n[{mode} {row['id']}] {row['question']}\nEXPECTED: {row['expected']}\nANSWER:   {row['answer']}")
            choice = ""
            while choice not in ("g", "b", "q"):
                choice = input("g = GOOD, b = BAD, q = quit: ").strip().lower()
            if choice == "q":
                return
            row["grade"] = "GOOD" if choice == "g" else "BAD"
            write_json(path, data)


if __name__ == "__main__":
    main()
