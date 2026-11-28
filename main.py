import argparse
import sys
from pathlib import Path
import datetime

parser = argparse.ArgumentParser(description='Find the longest run of consecutive ISO calendar dates. Duplicate dates count once.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    dates = sorted({datetime.date.fromisoformat(line.strip()) for line in data.splitlines() if line.strip()})
    best = count = 0
    previous = None
    for day in dates:
        count = count + 1 if previous and (day - previous).days == 1 else 1
        if count > best:
            best = count
            end = day
        previous = day
    print(f'{best} days: {end - datetime.timedelta(days=best-1)} through {end}' if best else '0 days')
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
