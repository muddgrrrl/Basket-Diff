import argparse
import sys
from pathlib import Path
import collections
import csv
import io

parser = argparse.ArgumentParser(description='Compare two sets of item quantities. Enter before or after, item, and integer quantity as three CSV columns. Repeated entries are summed.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    changes = collections.Counter()
    for group, item, quantity in csv.reader(io.StringIO(data)):
        if group not in ('before', 'after') or not item.strip() or int(quantity) < 0:
            raise ValueError('Expected before/after, item and nonnegative quantity')
        changes[item] += int(quantity) * (1 if group == 'after' else -1)
    for item, difference in sorted(changes.items()):
        if difference:
            print(f'{item}: {difference:+d}')
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
