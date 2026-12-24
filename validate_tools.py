#!/usr/bin/env python3
"""Validate AI Atlas records and detect duplicates."""
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = ['AI Chatbots','AI Agents','AI Coding','AI Writing','AI Image Generation','AI Video Generation','AI Audio and Music','AI Voice','AI Research','AI Productivity','AI Automation','AI Marketing','AI Sales','AI Business','AI Design','AI Education','AI Data Analytics','AI Finance','AI Healthcare','AI Developer Tools']
FIELDS = {'name': str, 'description': str, 'category': str, 'task': str, 'official_url': str, 'source_url': str, 'pricing': str, 'open_source': bool, 'logo': str, 'tags': list, 'date_added': str, 'last_updated': str, 'source': str}
def valid_url(value):
    p = urlparse(value)
    return p.scheme in ('https','http') and bool(p.netloc) and not p.username and not p.password

def validate(data):
    errors=[]; seen_names=set();seen_urls=set()
    if not isinstance(data,list): return ['Root must be a JSON array']
    for i,t in enumerate(data):
        if not isinstance(t,dict): errors.append(f'Row {i}: must be object');continue
        for key,typ in FIELDS.items():
            if key not in t or type(t[key]) is not typ: errors.append(f'Row {i}: invalid or missing {key}')
        if any(k not in t for k in FIELDS):continue
        if not t['name'].strip() or not t['description'].strip(): errors.append(f'Row {i}: name and description required')
        if t['category'] not in CATEGORIES:errors.append(f'Row {i}: invalid category')
        if t['pricing'] not in ('Free','Freemium','Paid','Unknown'):errors.append(f'Row {i}: invalid pricing')
        if not valid_url(t['official_url']):errors.append(f'Row {i}: invalid official URL')
        for field in ('source_url','logo'):
            if t[field] and not valid_url(t[field]):errors.append(f'Row {i}: invalid {field}')
        if any(not isinstance(tag,str) for tag in t['tags']):errors.append(f'Row {i}: tags must be strings')
        for field in ('date_added','last_updated'):
            if t[field]:
                try:
                    from datetime import date
                    date.fromisoformat(t[field])
                except ValueError:errors.append(f'Row {i}: invalid {field}')
        name=t['name'].strip().casefold();url=t['official_url'].rstrip('/').lower()
        if name in seen_names or url in seen_urls:errors.append(f'Row {i}: duplicate name or URL')
        seen_names.add(name);seen_urls.add(url)
    return errors
if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'data/tools.json'
    try: issues=validate(json.loads(path.read_text(encoding='utf-8')))
    except (ValueError,OSError) as e:issues=[str(e)]
    if issues:
        print('\n'.join(issues));sys.exit(1)
    print('Validation passed')
