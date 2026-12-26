"""Pick one nonblank line from a UTF-8 text file."""
import argparse
from pathlib import Path
import random

DEFAULT = Path(__file__).resolve().with_name('quotes.txt')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', type=Path, default=DEFAULT)
    args = parser.parse_args()
    try:
        lines = args.file.read_text(encoding='utf-8-sig').splitlines()
    except (OSError, UnicodeError) as exc:
        parser.exit(1, f'Cannot read quote file: {exc}\n')
    quotes = [line.strip() for line in lines if line.strip()]
    if not quotes:
        parser.exit(1, 'No quotes found. Add one quote per line.\n')
    print(random.choice(quotes))


if __name__ == '__main__':
    main()
