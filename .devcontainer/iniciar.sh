#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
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
