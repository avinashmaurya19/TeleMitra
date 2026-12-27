#!/usr/bin/env bash
# Generate missing platform targets without replacing app Dart code or pubspec.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
frontend="$root/frontend"
if [[ -d "$frontend/android" && -d "$frontend/ios" && -f "$frontend/.metadata" ]]; then
  echo "Android and iOS scaffolds already exist; nothing to generate."
  exit 0
fi

tmp="$(mktemp -d "${TMPDIR:-/tmp}/talemitra-mobile.XXXXXX")"
trap 'rm -rf -- "$tmp"' EXIT
flutter create --platforms=android,ios --org=com.acevertix \
  --project-name=talemitra --no-pub "$tmp/talemitra"

for platform in android ios; do
  if [[ ! -e "$frontend/$platform" ]]; then
    cp -R "$tmp/talemitra/$platform" "$frontend/$platform"
    echo "Added frontend/$platform"
  else
    echo "Preserved existing frontend/$platform"
  fi
done
if [[ ! -e "$frontend/.metadata" ]]; then
  cp "$tmp/talemitra/.metadata" "$frontend/.metadata"
fi

echo "Native scaffolds prepared. Run flutter pub get and flutter test in frontend/."
