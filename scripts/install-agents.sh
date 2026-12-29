#!/usr/bin/env bash
# Instala globalmente las skills, comandos y agentes de claude-for-legal-argentina
# para Antigravity, OpenCode y/o Claude Code, reescribiendo rutas `argentina/`
# a la ruta absoluta del repositorio para que funcionen desde cualquier carpeta.
set -euo pipefail

TARGET="all"
DRY_RUN=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      TARGET="${2:-}"
      shift 2
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      echo "Uso: $0 [--target antigravity|opencode|claude|all] [--dry-run]"
      exit 0
      ;;
    *)
      echo "Argumento desconocido: $1" >&2
      exit 2
      ;;
  esac
done

case "$TARGET" in
  antigravity|opencode|claude|all) ;;
  *)
    echo "Target inválido: $TARGET (usar antigravity|opencode|claude|all)" >&2
    exit 2
    ;;
esac

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
echo "Repo raíz: $REPO_ROOT"
echo "Target: $TARGET | Dry-run: $DRY_RUN"

install_tree() {
  local src_dir="$1"
  local dst_dir="$2"
  local label="$3"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[dry-run] Instalar $label: $src_dir -> $dst_dir (reescribiendo argentina/ -> $REPO_ROOT/argentina/)"
    find "$src_dir" -type f | sort | sed "s|^$src_dir/|  - |"
    return 0
  fi
  mkdir -p "$dst_dir"
  REPO_ROOT="$REPO_ROOT" SRC_DIR="$src_dir" DST_DIR="$dst_dir" python3 - <<'PYEOF'
import os, re
from pathlib import Path

repo = os.environ["REPO_ROOT"].rstrip("/")
src = Path(os.environ["SRC_DIR"])
dst = Path(os.environ["DST_DIR"])

pattern = re.compile(r'(?<![\w/])argentina/')
for f in sorted(src.rglob("*")):
    if not f.is_file():
        continue
    rel = f.relative_to(src)
    out = dst / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    if f.suffix.lower() == ".md":
        text = f.read_text(encoding="utf-8")
        # Reescribe rutas relativas argentina/ -> <repo>/argentina/ sin tocar URLs ni ya absolutas
        text = pattern.sub(f"{repo}/argentina/", text)
        out.write_text(text, encoding="utf-8")
    else:
        out.write_bytes(f.read_bytes())
PYEOF
  echo "OK: $label instalado en $dst_dir"
}

if [[ "$TARGET" == "antigravity" || "$TARGET" == "all" ]]; then
  install_tree "$REPO_ROOT/.agents/skills" "$HOME/.gemini/config/skills" "Antigravity skills"
fi

if [[ "$TARGET" == "opencode" || "$TARGET" == "all" ]]; then
  install_tree "$REPO_ROOT/.agents/skills" "$HOME/.config/opencode/skills" "OpenCode skills"
  install_tree "$REPO_ROOT/.opencode/commands" "$HOME/.config/opencode/commands" "OpenCode commands"
  install_tree "$REPO_ROOT/.opencode/agents" "$HOME/.config/opencode/agents" "OpenCode agents"
fi

if [[ "$TARGET" == "claude" || "$TARGET" == "all" ]]; then
  install_tree "$REPO_ROOT/.agents/skills" "$HOME/.claude/skills" "Claude Code skills"
fi

echo "Listo. Nota: argentina/legal.local.md no se toca ni se copia."
