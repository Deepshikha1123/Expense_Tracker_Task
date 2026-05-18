#!/usr/bin/env python3
"""
Build index.json of published specks.
Scans the `specks/` directory by default.
"""
import os
import json
import sys
import argparse
from speck_parser import parse_front_matter, validate_meta, validate_body


def scan_specks(root: str):
    for dirpath, dirs, files in os.walk(root):
        for fn in files:
            if fn.lower().endswith('.md'):
                yield os.path.join(dirpath, fn)


def build_index(root: str, out_path: str):
    entries = []
    for path in scan_specks(root):
        try:
            meta, body = parse_front_matter(path)
        except ValueError as e:
            print('Error parsing', path + ':', e, file=sys.stderr)
            # per plan: abort on corrupted front-matter
            raise
        # validate meta and body; abort on validation errors
        meta_errors = validate_meta(meta)
        body_errors = validate_body(meta, body)
        if meta_errors or body_errors:
            print('Validation errors in', path, file=sys.stderr)
            for err in meta_errors + body_errors:
                print('-', err, file=sys.stderr)
            raise ValueError('Validation failed for ' + path)
        if meta.get('status') == 'published':
            rel = os.path.relpath(path, os.getcwd())
            entries.append({
                'title': meta.get('title'),
                'path': rel.replace('\\', '/'),
                'tags': meta.get('tags', []),
                'created': meta.get('created'),
                'status': meta.get('status'),
            })
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(entries, f, indent=2, ensure_ascii=False)
    return entries


def parse_args():
    p = argparse.ArgumentParser(description='Build speck index')
    p.add_argument('--dir', default='specks', help='Directory to scan for specks')
    p.add_argument('--out', default='index.json', help='Output index file')
    return p.parse_args()


def main():
    args = parse_args()
    try:
        entries = build_index(args.dir, args.out)
    except Exception:
        print('Failed to build index', file=sys.stderr)
        sys.exit(2)
    print('Wrote', args.out, 'with', len(entries), 'entries')

if __name__ == '__main__':
    main()
