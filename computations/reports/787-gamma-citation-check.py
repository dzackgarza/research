#!/usr/bin/env python3
import glob
import re
import sys

UNPOLARIZED = re.compile(r'\\Gamma_(?:\{\\Co\}|\\Co)(?![A-Za-z0-9])')
POLARIZED = re.compile(r'\\Gamma_\{\\Co,\s*2\}')
D2A = 'def:coble-family-unpolarized'
D2B = 'def:coble-family-degree-two'


def main() -> int:
    bad = []
    pages = 0
    for path in sorted(glob.glob('writing/**/*.md', recursive=True)):
        text = open(path, encoding='utf-8', errors='ignore').read()
        has_u = bool(UNPOLARIZED.search(text))
        has_2 = bool(POLARIZED.search(text))
        if not (has_u or has_2):
            continue
        pages += 1
        d2a = D2A in text
        d2b = D2B in text
        if (has_u and not d2a) or (has_2 and not d2b):
            first = next((i, line.strip()[:110]) for i, line in enumerate(text.split('\n'), 1)
                         if UNPOLARIZED.search(line) or POLARIZED.search(line))
            bad.append((path, first, has_u, has_2, d2a, d2b))
    for path, first, has_u, has_2, d2a, d2b in bad:
        print(f'MISMATCH {path}: Gamma_Co={has_u} Gamma_Co,2={has_2} D2a={d2a} D2b={d2b}')
        print(f'         first use {first[0]}: {first[1]}')
    print(f'pages using either symbol: {pages}; per-symbol citation mismatches: {len(bad)}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
