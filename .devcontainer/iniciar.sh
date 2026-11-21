#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
if [[ "${1:-}" == "--actualizar" && -n "${CODESPACE_NAME:-}" && "$(git branch --show-current)" == "comite-preventivo" ]]; then
  if [[ -n "$(git status --porcelain)" ]]; then
    echo "Tienes cambios locales. Vigía abrirá tu copia de trabajo."
  elif ! git fetch --quiet origin refs/heads/comite-preventivo; then
    echo "Sin conexión con el repositorio. Se usará la revisión local."
  elif ! git merge --ff-only FETCH_HEAD; then
    echo "La rama tiene cambios propios. Se usará la revisión local."
  fi
fi
if ! curl -fsS -o /dev/null http://127.0.0.1:8000/index.html; then
  nohup python -m http.server 8000 --bind 127.0.0.1 --directory demo_viru/dist >/tmp/vigia-viru.log 2>&1 </dev/null &
  for intento in {1..25}; do
    if curl -fsS -o /dev/null http://127.0.0.1:8000/index.html 2>/dev/null; then break; fi
    sleep 0.2
  done
fi
curl -fsS -o /dev/null http://127.0.0.1:8000/index.html
if [[ -n "${CODESPACE_NAME:-}" ]]; then
  echo "Abre la demo privada en https://${CODESPACE_NAME}-8000.${GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN:-app.github.dev}/"
fi
