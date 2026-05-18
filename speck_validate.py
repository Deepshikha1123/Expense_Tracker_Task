#!/usr/bin/env python3
"""
CLI: speck_validate.py <file>
Validates front-matter and body rules; exits 0 on success, non-zero on failure.
"""
import argparse
import sys
from speck_parser import parse_front_matter, validate_meta, validate_body


def parse_args():
    p = argparse.ArgumentParser(description='Validate a speck markdown file')
    p.add_argument('path', help='Path to the speck markdown file')
    return p.parse_args()


def main():
    args = parse_args()
    try:
        meta, body = parse_front_matter(args.path)
    except ValueError as e:
        print('Error:', e, file=sys.stderr)
        sys.exit(2)
    errors = []
    errors.extend(validate_meta(meta))
    errors.extend(validate_body(meta, body))
    if errors:
        print('Validation failed:')
        for err in errors:
            print('-', err)
        sys.exit(2)
    print('Valid speck:', args.path)
    sys.exit(0)

if __name__ == '__main__':
    main()
