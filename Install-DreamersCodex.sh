#!/usr/bin/env bash
set -euo pipefail

codex_home="${CODEX_HOME:-$HOME/.codex}"
force=0

usage() {
  cat <<'EOF'
Usage: ./Install-DreamersCodex.sh [--force] [--codex-home PATH]

Installs Dreamers Codex-managed files into CODEX_HOME, or ~/.codex when CODEX_HOME is not set.
EOF
}

while (($#)); do
  case "$1" in
    -f|--force)
      force=1
      ;;
    --codex-home)
      shift
      if (($# == 0)); then
        echo "Missing value for --codex-home" >&2
        exit 1
      fi
      codex_home="$1"
      ;;
    --codex-home=*)
      codex_home="${1#*=}"
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
  shift
done

source_root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(mktemp -d "${TMPDIR:-/tmp}/dreamers-codex.XXXXXXXX")"
trap 'rm -rf -- "$repo_root"' EXIT
python3 "$source_root/scripts/build-codex.py" --output "$repo_root"
python3 "$source_root/scripts/codex_global_instructions.py" check --codex-home "$codex_home"

copy_dreamers_files() {
  local from="$1"
  local to="$2"
  local label="$3"
  local count=0

  if [[ ! -d "$from" ]]; then
    printf '  WARN: source not found, skipping: %s\n' "$from" >&2
    echo 0
    return 0
  fi

  mkdir -p "$to"

  shopt -s nullglob
  for src in "$from"/*; do
    [[ -f "$src" ]] || continue
    local name
    name="$(basename "$src")"
    local dest="$to/$name"
    if [[ -e "$dest" && $force -eq 0 ]]; then
      printf '  SKIP (exists): %s/%s - use --force to overwrite\n' "$label" "$name" >&2
      continue
    fi
    cp -f "$src" "$dest"
    cmp -s "$src" "$dest" || { printf 'Verification failed: %s\n' "$dest" >&2; return 1; }
    printf '  OK: %s/%s\n' "$label" "$name" >&2
    count=$((count + 1))
  done
  shopt -u nullglob

  echo "$count"
}

printf '\nDreamers Codex Installer\n'
printf 'Source:  %s\n' "$repo_root"
printf 'Target:  %s\n\n' "$codex_home"

total=0

printf '[agents]\n'
count="$(copy_dreamers_files "$repo_root/agents" "$codex_home/agents" "agents")"
total=$((total + count))

printf '[skills]\n'
if [[ -d "$repo_root/skills" ]]; then
  while IFS= read -r -d '' skill_dir; do
    skill_name="$(basename "$skill_dir")"
    if [[ "$skill_name" == "dreamers" || "$skill_name" == dreamers-* ]]; then
      count="$(copy_dreamers_files "$skill_dir" "$codex_home/skills/$skill_name" "skills/$skill_name")"
      total=$((total + count))
    fi
  done < <(find "$repo_root/skills" -mindepth 1 -maxdepth 1 -type d -print0 | sort -z)
fi

printf '[dreamers]\n'
for name in refs templates instructions; do
  count="$(copy_dreamers_files "$repo_root/dreamers/$name" "$codex_home/dreamers/$name" "dreamers/$name")"
  total=$((total + count))
done

printf '[global instructions]\n'
instruction_args=()
if ((force)); then instruction_args+=(--force); fi
python3 "$source_root/scripts/codex_global_instructions.py" install --codex-home "$codex_home" --package-root "$repo_root" "${instruction_args[@]}"

printf '\nInstalled %s Dreamers Codex file(s).\n\n' "$total"
