import argparse
import json
import sys
from .core import compare_reports, evaluate, load_cases


def main(argv=None):
    parser = argparse.ArgumentParser(prog="rag-eval")
    sub = parser.add_subparsers(dest="command", required=True)
    ev = sub.add_parser("evaluate")
    ev.add_argument("cases")
    ev.add_argument("--k", type=int, default=5)
    ev.add_argument("--output")
    comp = sub.add_parser("compare")
    comp.add_argument("before")
    comp.add_argument("after")
    comp.add_argument("--fail-on-regression", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "evaluate" and args.k <= 0:
        ev.error("--k must be positive")
    if args.command == "evaluate":
        report = evaluate(load_cases(args.cases), args.k)
        text = json.dumps(report, indent=2)
        if args.output:
            open(args.output, "w", encoding="utf-8").write(text + "\n")
        print(text)
    else:
        with open(args.before, encoding="utf-8") as before, open(args.after, encoding="utf-8") as after:
            try:
                report = compare_reports(json.load(before), json.load(after))
            except ValueError as exc:
                comp.error(str(exc))
        print(json.dumps(report, indent=2))
        return int(args.fail_on_regression and bool(report["regressions"] or report["missing_cases"]))
    return 0

if __name__ == "__main__":
    sys.exit(main())
