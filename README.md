# AI Atlas

Independent, free, static AI tool directory. Does not touch `github-trending`.

## Local preview

```sh
python scripts/validate_tools.py
python -m http.server 8000
```
Visit http://localhost:8000/ . No build step required.

## Add verified tools

`data/tools.json` starts empty deliberately. Add records manually, or prepare a JSON array using the schema below and run:

```sh
python scripts/import_tools.py --input /path/to/verified-tools.json
python scripts/import_tools.py --input /path/to/verified-tools.json --write
python scripts/validate_tools.py
```

Importer is dry-run by default and adds only new names/URLs; it never overwrites manually curated records. Pricing must be verified or `Unknown`. Example schema (not a real listing):

```json
{"name":"Example AI","description":"Example only","category":"AI Chatbots","task":"AI assistance","official_url":"https://example.com","source_url":"","pricing":"Unknown","open_source":false,"logo":"","tags":[],"date_added":"","last_updated":"","source":"Manual"}
```

## Publish

1. Create a **new public** GitHub repository `aneelv75/ai-atlas` (do not initialize it with files).
2. From this project folder run:

```sh
git init
git add .
git commit -m "Initial AI Atlas site"
git branch -M main
git remote add origin https://github.com/aneelv75/ai-atlas.git
git push -u origin main
```

3. In the new repo, open **Settings → Pages → Build and deployment → Deploy from a branch → main → /(root) → Save**.
4. Site URL: https://aneelv75.github.io/ai-atlas/
5. In **Actions**, run `Validate and update tools` manually or allow its daily schedule. Ensure workflow permissions allow write if you want automatic commits.

## Collection policy

The original inspiration site is not scraped by this project. Its robots.txt has specific restrictions, and permission for republication is not established. The workflow runs a safe no-op importer until a verified permitted source is configured. It does **not** automatically acquire new listings yet. Do not copy descriptions, images or listings without permission. Manual verified submissions and openly licensed data are preferred.

## Current limitations

- Trending rankings are not shown without a defensible signal.
- The submit button opens a GitHub issue form (repository must exist).
- No server-side search, accounts, or automatic scraping.
- Detail views use a modal, rather than separately indexed HTML pages.
