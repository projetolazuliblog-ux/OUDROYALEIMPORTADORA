#!/usr/bin/env python3
"""Assemble the publish folder (dist/) from the files stored in the repository root.

The site pages expect this layout:

    dist/
      index.html, <page>.html, _redirects, _headers, ...
      assets/
        site.css, site.js, perfumes.js, marca-*.webp, ...
        css/ js/ logos/ armaf/ lattafa/ ...   (one folder per brand/catalog)

In the repository the files live flat in the root: pages and loose images side by
side, and several asset folders packed as .zip files (css.zip, armaf.zip, ...).
This script rebuilds the expected structure on every deploy:

1. Copies the pages and Netlify config files (_redirects, _headers) to dist/.
2. Extracts every root .zip into dist/assets/ (each zip holds one folder).
3. Scans the pages and scripts for "assets/..." references and, for any file not
   yet in dist/, copies the root file with the same name into the right place.
4. Lists any referenced file that could not be found, so missing uploads are visible
   in the deploy log (the build is not failed because of them).

Uses only the Python standard library.
"""

import re
import shutil
import sys
import zipfile
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
ASSETS = DIST / "assets"

# Root files that are published as-is at the top level of the site.
TOP_LEVEL_SUFFIXES = {".html", ".json", ".txt", ".xml", ".ico"}
TOP_LEVEL_NAMES = {"_redirects", "_headers"}
# Files that should never be published.
SKIP_NAMES = {"README.md", "netlify.toml", Path(__file__).name, ".gitignore"}

# Matches asset paths used in HTML attributes, inline JS strings, JSON and CSS url().
ASSET_REF = re.compile(r"""assets/[^"'()<>\s\\`]+""")
SCANNED_SUFFIXES = {".html", ".js", ".css", ".json"}


def safe_extract(zip_path: Path, target: Path) -> int:
    """Extract a zip into target, refusing entries that would escape it."""
    count = 0
    target_resolved = target.resolve()
    with zipfile.ZipFile(zip_path) as zf:
        for member in zf.infolist():
            dest = (target / member.filename).resolve()
            if target_resolved not in dest.parents and dest != target_resolved:
                print(f"  ! skipped unsafe zip entry {member.filename!r} in {zip_path.name}")
                continue
            if member.is_dir():
                dest.mkdir(parents=True, exist_ok=True)
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(member) as src, open(dest, "wb") as out:
                shutil.copyfileobj(src, out)
            count += 1
    return count


def collect_refs() -> set[str]:
    refs: set[str] = set()
    for path in list(ROOT.iterdir()) + list(DIST.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in SCANNED_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for match in ASSET_REF.findall(text):
            ref = unquote(match.split("?", 1)[0].split("#", 1)[0]).rstrip(".,;")
            if ref and not ref.endswith("/"):
                refs.add(ref)
    return refs


def main() -> int:
    if DIST.exists():
        shutil.rmtree(DIST)
    ASSETS.mkdir(parents=True)

    root_files = {
        p.name: p
        for p in ROOT.iterdir()
        if p.is_file() and not p.name.startswith(".") and p.name not in SKIP_NAMES
    }

    # 1. Pages and Netlify config files.
    pages = 0
    for name, path in root_files.items():
        if path.suffix.lower() in TOP_LEVEL_SUFFIXES or name in TOP_LEVEL_NAMES:
            shutil.copy2(path, DIST / name)
            pages += 1
    print(f"Copied {pages} pages/config files to dist/")

    # 2. Zipped asset folders.
    for name, path in sorted(root_files.items()):
        if path.suffix.lower() == ".zip":
            n = safe_extract(path, ASSETS)
            print(f"Extracted {n} files from {name} into dist/assets/")

    # 3. Loose root files referenced as assets/... by the pages.
    copied = 0
    missing: list[str] = []
    for ref in sorted(collect_refs()):
        dest = DIST / ref
        if dest.exists():
            continue
        source = root_files.get(Path(ref).name)
        if source is None:
            missing.append(ref)
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, dest)
        copied += 1
    print(f"Placed {copied} loose root files into dist/assets/")

    # 4. Report anything the pages reference that is not in the repository.
    if missing:
        print(f"\nWARNING: {len(missing)} referenced files are not in the repository:")
        for ref in missing:
            print(f"  - {ref}")

    total = sum(1 for p in DIST.rglob("*") if p.is_file())
    print(f"\ndist/ is ready with {total} files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
