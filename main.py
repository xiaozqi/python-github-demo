"""A small Python project for practising the GitHub workflow.

Default run shows a demo report. Use --interactive to enter your own data.
"""

import sys

from utils import build_report

SAMPLE_NAME = "xichangxueyuan"
SAMPLE_SCORES = [92, 88, 95]


def interactive_report():
    name = input("Student name: ").strip() or "Anonymous"
    raw_scores = input("Scores separated by commas: ")
    scores = [float(item.strip()) for item in raw_scores.split(",") if item.strip()]
    print()
    print(build_report(name, scores))


def main():
    if "--interactive" in sys.argv:
        interactive_report()
        return

    print("=== Python GitHub Demo ===")
    print(build_report(SAMPLE_NAME, SAMPLE_SCORES))
    print()
    print("Tip: run 'python3 main.py --interactive' to enter your own scores.")


if __name__ == "__main__":
    main()
