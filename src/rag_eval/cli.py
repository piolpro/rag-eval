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
    args = parser.parse_args(argv)
    if args.command == "evaluate":
        report = evaluate(load_cases(args.cases), args.k)
        text = json.dumps(report, indent=2)
        if args.output:
            open(args.output, "w", encoding="utf-8").write(text + "\n")
        print(text)
    else:
        print(json.dumps(compare_reports(json.load(open(args.before, encoding="utf-8")), json.load(open(args.after, encoding="utf-8"))), indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
