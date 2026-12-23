#!/usr/bin/env python3
"""Count the ticked boxes in steps/*.md and update the table in README.md."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
START, END = "<!-- progress:start -->", "<!-- progress:end -->"


def bar(done, total, width=20):
    filled = width * done // total if total else 0
    return "█" * filled + "░" * (width - filled)


def main():
    rows, all_done, all_total = [], 0, 0
    for path in sorted((ROOT / "steps").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        title = re.search(r"^# (.+)$", text, re.M).group(1)
        boxes = re.findall(r"^\s*- \[([ xX])\]", text, re.M)
        done = sum(b != " " for b in boxes)
        status = "Done" if done == len(boxes) else "In progress" if done else "Not started"
        rows.append(f"| [{title}](steps/{path.name}) | {done} of {len(boxes)} | {status} |")
        all_done += done
        all_total += len(boxes)

    percent = 100 * all_done // all_total if all_total else 0
    table = "\n".join([
        f"`{bar(all_done, all_total)}` **{percent}%** ({all_done} of {all_total})",
        "", "| Step | Ticked | Status |", "|---|---|---|", *rows,
    ])

    readme = ROOT / "README.md"
    before, rest = readme.read_text(encoding="utf-8").split(START)
    after = rest.split(END)[1]
    readme.write_text(f"{before}{START}\n{table}\n{END}{after}", encoding="utf-8")
    print(f"{all_done} of {all_total} done ({percent}%)")


if __name__ == "__main__":
    main()
