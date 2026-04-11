#!/usr/bin/env python3
"""
Patch a Homebrew formula's url/sha256 fields for pre-built binary releases.

Reads configuration from environment variables:
  FORMULA_FILE  - path to the .rb formula file
  REPO          - GitHub repo (owner/name)
  TAG           - full release tag (e.g. stacked-prs-v1.2.0)
  BINARY_NAME   - binary filename inside each tarball (e.g. stacked-prs)
  CHECKSUMS     - JSON object mapping Deno target names to SHA256 hashes
"""
import json
import os
import re
import sys

formula_file = os.environ["FORMULA_FILE"]
repo = os.environ["REPO"]
tag = os.environ["TAG"]
binary_name = os.environ["BINARY_NAME"]
checksums = json.loads(os.environ["CHECKSUMS"])

with open(formula_file) as f:
    content = f.read()

for target, sha256 in checksums.items():
    asset = f"{binary_name}-{target}.tar.gz"
    new_url = f"https://github.com/{repo}/releases/download/{tag}/{asset}"
    pattern = (
        r'([ \t]*)url\s+"https://[^"]*' + re.escape(asset) + r'"'
        r'(\n[ \t]*sha256\s+)"[^"]*"'
    )
    replacement = r'\1url "' + new_url + r'"\2"' + sha256 + '"'
    updated = re.sub(pattern, replacement, content)
    if updated == content:
        print(f"Error: no match found for asset {asset}", file=sys.stderr)
        sys.exit(1)
    content = updated

m = re.search(r'v(\d+\.\d+\.\d+)$', tag)
if m:
    version = m.group(1)
    content = re.sub(r'([ \t]*version\s+")[^"]*"', r'\g<1>' + version + '"', content)

with open(formula_file, "w") as f:
    f.write(content)

print(f"Successfully patched {formula_file}")
