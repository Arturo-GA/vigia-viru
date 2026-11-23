#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
branch=$(git branch --show-current)
if [[ "${1:-}" == "--actualizar" && -n "${CODESPACE_NAME:-}" && "$branch" =~ ^(reserva-chiclayo|comite-preventivo|prevencion-mercados|main)$ ]]; then
  if [[ -n "$(git status --porcelain)" ]]; then
    echo "Tienes cambios locales. Vigía abrirá tu copia de trabajo."
  elif ! git fetch --quiet origin "refs/heads/$branch"; then
    echo "Sin conexión con el repositorio. Se usará la revisión local."
  elif ! git merge --ff-only FETCH_HEAD; then
    echo "La rama tiene cambios propios. Se usará la revisión local."
  fi
fi
demo_url=http://127.0.0.1:8000/reserva.html
if ! curl -fsS -o /dev/null "$demo_url" 2>/dev/null; then
  nohup python -m http.server 8000 --bind 127.0.0.1 --directory demo_viru/dist >/tmp/vigia-viru.log 2>&1 </dev/null &
  for intento in {1..25}; do
    if curl -fsS -o /dev/null "$demo_url" 2>/dev/null; then break; fi
    sleep 0.2
  done
fi
curl -fsS -o /dev/null "$demo_url"
if [[ -n "${CODESPACE_NAME:-}" ]]; then
  echo "Abre la demo privada en https://${CODESPACE_NAME}-8000.${GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN:-app.github.dev}/reserva.html"
fi
