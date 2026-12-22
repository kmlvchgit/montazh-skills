#!/usr/bin/env bash
# Собирает Craft Anything CLI (MIT/Apache-2.0) в work/craft-anything/craft-anything-cli для MCP-сервера из .mcp.json.
# Сборка в облаке заняла 8 мин 44 с при проверке 30.11.2026. Один раз за сессию. Режим по умолчанию — Clean room.
set -e
cd "$(dirname "$0")/.."
mkdir -p work/craft-anything
[ -x work/craft-anything/craft-anything-cli ] && { echo "уже собран"; exit 0; }
[ -d work/craft-anything/src ] || git clone -q --depth 1 https://github.com/storytold/craft-anything.git work/craft-anything/src
(cd work/craft-anything/src && cargo build --release -p craft-anything-cli)
cp work/craft-anything/src/target/release/craft-anything-cli work/craft-anything/
work/craft-anything/craft-anything-cli doctor | head -c 400
