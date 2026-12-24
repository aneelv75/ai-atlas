#!/usr/bin/env python3
"""Safe manual JSON importer. No third-party directory scraping is enabled by default.

Import a JSON array of explicitly permitted, verified tool records. Existing
records are never overwritten. Dry-run by default; --write persists changes.
"""
import argparse
import json
from datetime import date
from pathlib import Path
from validate_tools import validate

ROOT=Path(__file__).resolve().parents[1]
def key(record):return record['name'].strip().casefold(),record['official_url'].rstrip('/').lower()
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--input',type=Path,help='JSON file of verified, licensed or manually curated records')
    parser.add_argument('--write',action='store_true',help='Persist additions (default: dry run)')
    args=parser.parse_args()
    target=ROOT/'data/tools.json'
    current=json.loads(target.read_text(encoding='utf-8'))
    if not args.input:
        print('No input supplied; automated third-party scraping disabled. Existing records unchanged.')
        return
    incoming=json.loads(args.input.read_text(encoding='utf-8'))
    problems=validate(incoming)
    if problems:raise SystemExit('\n'.join(problems))
    names={key(x)[0] for x in current};urls={key(x)[1] for x in current}
    added=0
    for record in incoming:
        name,url=key(record)
        if name in names or url in urls:continue
        record=dict(record)
        record['date_added']=record['date_added'] or date.today().isoformat()
        record['last_updated']=record['last_updated'] or record['date_added']
        current.append(record);names.add(name);urls.add(url);added+=1
    problems=validate(current)
    if problems:raise SystemExit('\n'.join(problems))
    print(f'{added} new records; mode: {"write" if args.write else "dry-run"}')
    if args.write and added:target.write_text(json.dumps(current,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':main()
