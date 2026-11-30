#!/usr/bin/env bash
set -euo pipefail
expected="verified-crate/miniproto-$RELEASE_VERSION.crate"
registry="registry-miniproto-$RELEASE_VERSION.crate"
registry_metadata_url="https://crates.io/api/v1/crates/miniproto/$RELEASE_VERSION"
registry_url="https://crates.io/api/v1/crates/miniproto/$RELEASE_VERSION/download"
curl_args=(--location --silent --show-error --user-agent "miniproto-release-publisher (https://github.com/EDM115/miniproto)")

if ! existing_status="$(curl "${curl_args[@]}" --output registry-version.json --write-out '%{http_code}' "$registry_metadata_url")"; then
  printf 'could not determine whether crates.io already contains miniproto %s\n' "$RELEASE_VERSION" >&2
  exit 1
fi
if [[ "$existing_status" == "200" ]]; then
  curl "${curl_args[@]}" --fail --output "$registry" "$registry_url"
  cmp --silent "$expected" "$registry" || {
    printf 'existing crates.io archive differs from the attested build artifact\n' >&2
    exit 1
  }
  printf 'crates.io already contains the attested Cargo package; no duplicate publish is needed.\n'
  exit 0
fi
if [[ "$existing_status" != "404" ]]; then
  printf 'unexpected crates.io lookup status before publication: %s\n' "$existing_status" >&2
  exit 1
fi

cargo publish --locked -p miniproto
for attempt in {1..12}; do
  if curl "${curl_args[@]}" --fail \
    "$registry_url" \
    --output "$registry"; then
    break
  fi
  if [[ $attempt -eq 12 ]]; then
    printf 'crates.io package did not become downloadable after publication\n' >&2
    exit 1
  fi
  sleep 10
done
cmp --silent "$expected" "$registry" || {
  printf 'published crates.io archive differs from the attested build artifact; keep the GitHub release as a draft and inspect/yank the crate\n' >&2
  exit 1
}
printf 'Published crates.io archive exactly matches the attested build artifact.\n'
