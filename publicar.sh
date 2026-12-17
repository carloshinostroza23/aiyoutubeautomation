#!/usr/bin/env bash
# Copia las skills de la academia desde ~/.claude/skills al plugin y publica en GitHub.
# Uso: bash publicar.sh "mensaje opcional"
set -euo pipefail
cd "$(dirname "$0")"
SKILLS=(radiografia-empaque-yt guion-puente-logico edicion-capcut)
for s in "${SKILLS[@]}"; do
  rm -rf "plugins/aiyoutubeautomation/skills/$s"
  cp -r "$HOME/.claude/skills/$s" "plugins/aiyoutubeautomation/skills/$s"
  find "plugins/aiyoutubeautomation/skills/$s" -name "__pycache__" -type d -prune -exec rm -rf {} +
done
claude plugin validate . 
git add -A
if git diff --cached --quiet; then echo "Sin cambios: nada que publicar."; exit 0; fi
git commit -m "${1:-Actualizar skills $(date +%Y-%m-%d)}"
git push
echo "Publicado. Los alumnos lo reciben en su próxima sesión de Claude Code."
