#!/usr/bin/env bash
# Sondea hasta que el server de whisper esté listo (Ctrl-C para cortar).
set -euo pipefail
URL="${1:-http://10.8.0.11:8003/health}"
until curl -sf "$URL" >/dev/null; do
  echo "vLLM aún cargando..."
  sleep 5
done
echo "✅ Listo"
