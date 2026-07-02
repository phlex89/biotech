#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Install biotech Codex skills.

Usage:
  scripts/install_skills.sh --link [--force]
  scripts/install_skills.sh --copy [--force]
  scripts/install_skills.sh --dry-run

Options:
  --link     Symlink skills into ${CODEX_HOME:-$HOME/.codex}/skills.
  --copy     Copy skills into ${CODEX_HOME:-$HOME/.codex}/skills.
  --dry-run  Print what would be installed.
  --force    Replace existing non-managed targets with the same name.
USAGE
}

mode="${1:-}"
if [[ -z "$mode" || "$mode" == "-h" || "$mode" == "--help" ]]; then
  usage
  exit 0
fi

case "$mode" in
  --link|--copy|--dry-run) ;;
  *)
    echo "Unknown mode: $mode" >&2
    usage >&2
    exit 2
    ;;
esac

force=0
if [[ "${2:-}" == "--force" ]]; then
  force=1
elif [[ -n "${2:-}" ]]; then
  echo "Unknown option: $2" >&2
  usage >&2
  exit 2
fi

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/.." && pwd)"
codex_home="${CODEX_HOME:-$HOME/.codex}"
dest_dir="$codex_home/skills"

if [[ "$mode" != "--dry-run" ]]; then
  mkdir -p "$dest_dir"
fi

installed=0
for skill_dir in "$repo_root"/skills/*; do
  [[ -d "$skill_dir" ]] || continue
  [[ -f "$skill_dir/SKILL.md" ]] || continue

  name="$(basename "$skill_dir")"
  target="$dest_dir/$name"

  echo "$name -> $target"
  if [[ "$mode" == "--dry-run" ]]; then
    continue
  fi

  if [[ -e "$target" || -L "$target" ]]; then
    if [[ -L "$target" || -f "$target/.installed-from-biotech-repo" || "$force" -eq 1 ]]; then
      rm -rf "$target"
    else
      echo "Refusing to replace existing target without --force: $target" >&2
      exit 1
    fi
  fi

  if [[ "$mode" == "--link" ]]; then
    ln -s "$skill_dir" "$target"
  else
    cp -R "$skill_dir" "$target"
    touch "$target/.installed-from-biotech-repo"
  fi
  installed=$((installed + 1))
done

if [[ "$mode" == "--dry-run" ]]; then
  echo "Dry run complete."
else
  echo "Installed $installed skills into $dest_dir"
fi
