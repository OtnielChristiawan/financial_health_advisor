#!/usr/bin/env bash
set -euo pipefail

project_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_root"

backend_port="${BACKEND_PORT:-8765}"
frontend_port="${FRONTEND_PORT:-5273}"
java_bin="$project_root/.render/java25/bin/java"

if [[ ! -x "$java_bin" ]]; then
  echo "Java 25 belum ada. Menjalankan scripts/install-java25.sh ..."
  bash scripts/install-java25.sh
fi

export JAVA25="$java_bin"
export PYTHONPATH="$project_root"

cleanup() {
  [[ -n "${backend_pid:-}" ]] && kill "$backend_pid" 2>/dev/null || true
  [[ -n "${frontend_pid:-}" ]] && kill "$frontend_pid" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

python3 -m uvicorn backend.app.main:app --host 127.0.0.1 --port "$backend_port" &
backend_pid=$!

for _ in $(seq 1 30); do
  if curl -fsS "http://127.0.0.1:${backend_port}/api/health" >/dev/null 2>&1; then
    break
  fi
  sleep 1
done

if ! curl -fsS "http://127.0.0.1:${backend_port}/api/health" >/dev/null 2>&1; then
  echo "Backend gagal start di port ${backend_port}." >&2
  exit 1
fi

echo "Backend  : http://127.0.0.1:${backend_port} (health OK)"

cd "$project_root/frontend"
VITE_API_PROXY_TARGET="http://127.0.0.1:${backend_port}" npm run dev -- --port "$frontend_port" &
frontend_pid=$!

echo "Frontend : http://127.0.0.1:${frontend_port}"
echo "Login demo: admin_trial / 12345"
echo "Tekan Ctrl+C untuk menghentikan keduanya."

wait
