# Gullak Original Document Library

Public catalog and permanent PDF mirror for **Gullak** (`gullak.co.in`), keeping RBI Master Directions, Amendment Directions, RBI Committee Reports (including FREE-AI), CERT-In Advisories, and national policy frameworks accessible with zero database storage cost.

## Structure
- `catalog.json`: Live index fetched directly by Gullak via jsDelivr CDN (`https://cdn.jsdelivr.net/gh/abhinaykumar92/gullak-doc-library@main/catalog.json`).
- **GitHub Releases** (binary PDF mirrors, so Git history stays lightweight):
  - `rbi-master-directions`
  - `rbi-amendment-directions`
  - `rbi-committee-reports`
  - `certin-advisories`
  - `policy-frameworks`
- `scripts/sync_library.py`: Daily collector for official RBI and CERT-In RSS feeds.

## Enabling daily auto-sync on GitHub
Copy `scripts/sync-library.workflow.yml` to `.github/workflows/sync-library.yml` in the GitHub web UI (one-time step). It uses the built-in `GITHUB_TOKEN` with no extra API keys needed.