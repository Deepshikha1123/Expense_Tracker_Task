#!/usr/bin/env python3
"""
Minimal speck management CLI: add, list, show
Uses speck_index to list published specks and create template specks.
"""
import argparse
import os
import json
from datetime import datetime
from speck_parser import parse_front_matter

SPECKS_DIR = 'specks'
META_START = '<!--speck-meta-start-->'
META_END = '<!--speck-meta-end-->'


def slugify(title: str) -> str:
    s = title.lower()
    out = []
    for ch in s:
        if ch.isalnum():
            out.append(ch)
        else:
            out.append('-')
    slug = ''.join(out)
    while '--' in slug:
        slug = slug.replace('--', '-')
    slug = slug.strip('-')
    return slug or 'speck'


def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)


def cmd_add(args):
    ensure_dir(SPECKS_DIR)
    title = args.title.strip()
    fname = slugify(title) + '.md'
    path = os.path.join(SPECKS_DIR, fname)
    # avoid overwrite
    base, ext = os.path.splitext(path)
    i = 1
    while os.path.exists(path):
        path = f"{base}-{i}{ext}"
        i += 1
    meta = {
        'title': title,
        'tags': [t.strip() for t in args.tags.split(',')] if args.tags else [],
        'author': args.author or '',
        'created': datetime.today().date().isoformat(),
        'status': args.status,
    }
    if args.opinion:
        meta['opinion'] = True
    with open(path, 'w', encoding='utf-8') as f:
        f.write(META_START + '\n')
        json.dump(meta, f, indent=2)
        f.write('\n' + META_END + '\n\n')
        f.write(args.body or '- short description -')
    print('Wrote', path)


def cmd_list(args):
    # reuse speck_index to get entries, but import here to avoid circular
    try:
        import speck_index as si
        entries = si.build_index(SPECKS_DIR, args.out or 'index.json')
    except Exception as e:
        print('Failed to build index:', e)
        return
    for e in entries:
        print(f"{e.get('title') or '<no title>'}  [{e.get('path')}]  tags={','.join(e.get('tags',[]))}")


def cmd_show(args):
    # accept path or title slug
    target = args.name
    # try direct path
    if os.path.exists(target):
        p = target
    else:
        candidate = os.path.join(SPECKS_DIR, target)
        if os.path.exists(candidate):
            p = candidate
        else:
            # try slug + .md
            slug = target if target.endswith('.md') else (target + '.md')
            p = os.path.join(SPECKS_DIR, slug)
            if not os.path.exists(p):
                print('Not found:', target)
                return
    with open(p, 'r', encoding='utf-8') as f:
        print(f.read())


def parse_args():
    p = argparse.ArgumentParser(description='Speck CLI (add/list/show)')
    sub = p.add_subparsers(dest='command')
    a = sub.add_parser('add')
    a.add_argument('--title', required=True)
    a.add_argument('--tags', help='comma-separated tags')
    a.add_argument('--author', help='author name')
    a.add_argument('--status', default='draft', choices=['draft','published','archived'])
    a.add_argument('--opinion', action='store_true')
    a.add_argument('--body', help='optional body text')
    sub.add_parser('list').add_argument('--out', help='index output')
    s = sub.add_parser('show')
    s.add_argument('name', help='filename or slug or path')
    return p.parse_args()


def main():
    args = parse_args()
    if args.command == 'add':
        cmd_add(args)
    elif args.command == 'list':
        cmd_list(args)
    elif args.command == 'show':
        cmd_show(args)
    else:
        print('command required: add, list, show')

if __name__ == '__main__':
    main()
