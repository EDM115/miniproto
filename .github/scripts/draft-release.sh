#!/usr/bin/env bash
set -euo pipefail
python -m tools.release_artifacts notes \
  --changelog CHANGELOG.md \
  --output-dir release-metadata
release_args=(
  "$RELEASE_TAG"
  --repo "$GITHUB_REPOSITORY"
  --draft
  --prerelease="$PRERELEASE"
  --title "$(cat release-metadata/release-title.txt)"
  --notes-file release-metadata/release-notes.md
)
release_assets=(release-assets/*)
existing_release_id="$(gh api "repos/$GITHUB_REPOSITORY/releases" --paginate --jq ".[] | select(.tag_name == \"$RELEASE_TAG\") | .id")"
if [[ -n "$existing_release_id" ]]; then
  if [[ ! "$existing_release_id" =~ ^[1-9][0-9]*$ ]]; then
    printf 'multiple GitHub releases already use %s\n' "$RELEASE_TAG" >&2
    exit 1
  fi
  gh api "repos/$GITHUB_REPOSITORY/releases/$existing_release_id" > existing-release.json
  python - <<'PY'
import hashlib
import json
import os
from pathlib import Path

release = json.loads(Path("existing-release.json").read_text(encoding="utf-8"))
if release.get("draft") is not True or release.get("target_commitish") != os.environ["SOURCE_SHA"]:
    raise SystemExit("existing GitHub release must be a draft targeting the verified source commit")
expected = {path.name: path for path in Path("release-assets").iterdir() if path.is_file()}
assets = release["assets"]
existing_names = {asset["name"] for asset in assets}
if len(existing_names) != len(assets) or existing_names - expected.keys():
    raise SystemExit("existing GitHub draft contains duplicate or unexpected assets")
for asset in assets:
    digest = "sha256:" + hashlib.sha256(expected[asset["name"]].read_bytes()).hexdigest()
    if asset.get("digest") != digest:
        raise SystemExit(f"existing GitHub draft asset differs from the attested candidate: {asset['name']}")
missing = [path.as_posix() + "\n" for name, path in sorted(expected.items()) if name not in existing_names]
Path("release-metadata/assets-to-upload.txt").write_text("".join(missing), encoding="utf-8", newline="\n")
PY
  mapfile -t release_assets < release-metadata/assets-to-upload.txt
  gh release edit "${release_args[@]}"
else
  gh release create "${release_args[@]}" --target "$SOURCE_SHA"
fi
if [[ ${#release_assets[@]} -gt 0 ]]; then
  gh release upload "$RELEASE_TAG" --repo "$GITHUB_REPOSITORY" "${release_assets[@]}"
fi
