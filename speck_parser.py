"""
Front-matter parser and validator for specks.
Standard library only: json, datetime, os.
"""
import json
from datetime import datetime
from typing import Tuple, Dict

META_START = '<!--speck-meta-start-->'
META_END = '<!--speck-meta-end-->'


def parse_front_matter(path: str) -> Tuple[Dict, str]:
    """Read file, extract JSON front-matter and body.

    Returns: (meta_dict, body_text)
    Raises ValueError on missing markers or invalid JSON.
    """
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    start = text.find(META_START)
    end = text.find(META_END)
    if start == -1 or end == -1 or end < start:
        raise ValueError(f'Missing or malformed front-matter markers in {path}')
    jtext = text[start + len(META_START):end].strip()
    try:
        meta = json.loads(jtext)
    except json.JSONDecodeError as e:
        raise ValueError(f'Invalid JSON front-matter in {path}: {e}')
    body = text[end + len(META_END):].strip()
    return meta, body


def validate_meta(meta: Dict) -> list:
    """Return a list of error messages for meta; empty list means valid."""
    errors = []
    title = meta.get('title')
    if not title or not isinstance(title, str):
        errors.append('title: missing or not a string')
    else:
        words = title.strip().split()
        if len(words) > 8:
            errors.append('title: longer than 8 words')
    tags = meta.get('tags')
    if not isinstance(tags, list) or len(tags) < 1 or len(tags) > 3:
        errors.append('tags: must be an array with 1..3 items')
    author = meta.get('author')
    if not author or not isinstance(author, str):
        errors.append('author: missing or not a string')
    created = meta.get('created')
    if not created or not isinstance(created, str):
        errors.append('created: missing or not a string')
    else:
        try:
            datetime.fromisoformat(created)
        except Exception:
            errors.append('created: not a valid ISO date')
    status = meta.get('status')
    if status not in ('draft', 'published', 'archived'):
        errors.append("status: must be one of 'draft','published','archived'")
    # opinion is optional
    return errors


def validate_body(meta: Dict, body: str) -> list:
    """Basic body validation: at least one paragraph; if opinion True, check Tradeoffs present."""
    errors = []
    paragraphs = [p for p in (line.strip() for line in body.split('\n\n')) if p]
    if len(paragraphs) < 1:
        errors.append('body: must contain at least one paragraph')
    if meta.get('opinion'):
        # check for 'Tradeoffs' heading
        if 'tradeoff' not in body.lower() and 'tradeoffs' not in body.lower():
            errors.append("body: opinionated speck should include a 'Tradeoffs' section")
    return errors
