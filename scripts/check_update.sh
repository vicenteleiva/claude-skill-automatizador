#!/usr/bin/env bash
# check_update.sh — Verifica si hay una nueva versión de la skill `automatizador`
# en el repo público de GitHub. Imprime un JSON con el resultado.
#
# Uso:
#   bash scripts/check_update.sh
#
# Salida (stdout, JSON en una línea):
#   {"status": "up_to_date" | "update_available" | "error",
#    "current": "1.0.0", "latest": "1.1.0",
#    "skill_url": "https://github.com/.../releases/latest/download/automatizador.skill"}
#
# Exit codes:
#   0 = up_to_date
#   1 = update_available
#   2 = error (sin red, repo inaccesible, etc.)

set -u

REPO_OWNER="vicenteleiva"
REPO_NAME="claude-skill-automatizador"
BRANCH="main"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
VERSION_FILE="$SKILL_DIR/VERSION"

REMOTE_VERSION_URL="https://raw.githubusercontent.com/${REPO_OWNER}/${REPO_NAME}/${BRANCH}/VERSION"
SKILL_DOWNLOAD_URL="https://github.com/${REPO_OWNER}/${REPO_NAME}/releases/latest/download/automatizador.skill"
REPO_URL="https://github.com/${REPO_OWNER}/${REPO_NAME}"

if [[ ! -f "$VERSION_FILE" ]]; then
  echo '{"status":"error","reason":"missing_local_version"}'
  exit 2
fi

CURRENT="$(tr -d '[:space:]' < "$VERSION_FILE")"

LATEST="$(curl -fsSL --max-time 8 "$REMOTE_VERSION_URL" 2>/dev/null | tr -d '[:space:]')"

if [[ -z "$LATEST" ]]; then
  printf '{"status":"error","reason":"network_or_repo_unreachable","current":"%s","repo_url":"%s"}\n' \
    "$CURRENT" "$REPO_URL"
  exit 2
fi

if [[ "$CURRENT" == "$LATEST" ]]; then
  printf '{"status":"up_to_date","current":"%s","latest":"%s"}\n' "$CURRENT" "$LATEST"
  exit 0
fi

printf '{"status":"update_available","current":"%s","latest":"%s","skill_url":"%s","repo_url":"%s"}\n' \
  "$CURRENT" "$LATEST" "$SKILL_DOWNLOAD_URL" "$REPO_URL"
exit 1
