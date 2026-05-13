#!/bin/bash

cd "$(dirname "$0")"

if ! command -v uv &> /dev/null; then
    echo "ERROR: 'uv' no está instalado. Instalalo con: curl -Ls https://astral.sh/uv/install.sh | sh"
    exit 1
fi

echo "Sincronizando dependencias con uv..."
uv sync

echo "Levantando el servidor dentro del entorno virtual..."
uv run uvicorn src.main:app --reload
