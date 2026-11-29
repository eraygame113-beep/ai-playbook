import argparse
import sys

from spendlog.parser import ParseError, parse_lines
from spendlog.summary import filter_month, format_report, total_by_category


def build_parser():
    p = argparse.ArgumentParser(prog="spendlog", description="Summarize expenses.")
    p.add_argument("file", help="CSV file with date,category,amount lines")
    p.add_argument("--month", help="only this month, as YYYY-MM")
    return p


def run(file_lines, month=None):
    entries = parse_lines(file_lines)
    if month:
        year_text, month_text = month.split("-")
        entries = filter_month(entries, int(year_text), int(month_text))
    return format_report(total_by_category(entries))


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        with open(args.file) as f:
            print(run(f, args.month))
    except (OSError, ParseError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
