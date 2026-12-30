#!/bin/zsh
# Usage: pack-plugin-zip.sh <output.zip> <LICENSE> <bundle.vst3|.component|.clap|.app>...
set -euo pipefail

fail() { print -ru2 -- "$1"; exit 1; }

(( $# >= 3 )) || fail "Usage: ${0:t} <output.zip> <LICENSE> <bundle.vst3|.component|.clap|.app>..."

install_txt="${0:A:h:h}/docs/INSTALL-PLUGINS.txt"
zip_path="${1:A}"
license="$2"
shift 2

[[ "$zip_path" == *.zip ]] || fail "Output must end in .zip: $zip_path"
[[ -n "${zip_path:t:r}" ]] || fail "Output must have a filename before .zip: $zip_path"
[[ -f "$install_txt" ]] || fail "Missing install notes: $install_txt"
[[ -f "$license" ]] || fail "Missing license: $license"

work="$(mktemp -d "${TMPDIR:-/tmp}/pack-plugin-zip.XXXXXX")"
trap 'rm -rf "$work"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
stage="$work/${zip_path:t:r}"
mkdir "$stage"

for bundle in "$@"; do
  bundle="${bundle%/}"
  [[ -e "$bundle" ]] || fail "Missing bundle: $bundle"
  case "$bundle" in
    *.vst3|*.component|*.clap|*.app) ;;
    *) fail "Unsupported bundle type: $bundle" ;;
  esac
  # ditto would silently merge two bundles with the same name.
  [[ ! -e "$stage/${bundle:t}" ]] || fail "Duplicate bundle name: ${bundle:t}"
  ditto --norsrc --noextattr --noqtn "$bundle" "$stage/${bundle:t}"
done
cp "$license" "$stage/LICENSE"
cp "$install_txt" "$stage/INSTALL.txt"
find "$stage" -name .DS_Store -delete

ditto -c -k --norsrc --noextattr --noqtn --keepParent "$stage" "$work/out.zip"
listing="$(unzip -Z1 "$work/out.zip")"
[[ "$listing" != *__MACOSX* ]] || fail "Archive contains __MACOSX metadata"
[[ $'\n'"$listing"$'\n' == *$'\n'"${zip_path:t:r}/INSTALL.txt"$'\n'* ]] || fail "Archive is missing INSTALL.txt"

mkdir -p "${zip_path:h}"
mv -f "$work/out.zip" "$zip_path"
print -r -- "Created $zip_path"
