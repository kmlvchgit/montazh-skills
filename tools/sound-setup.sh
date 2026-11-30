#!/usr/bin/env bash
# Готовит звуки для монтажа в новой сессии (один раз за сессию; выгрузка заняла 7 мин 38 с при проверке 30.11.2026):
# ставит earshot, выгружает 799 звуков в work/sfx-library/earshot и подключает их к скиллу real-sfx.
set -e
cd "$(dirname "$0")/.."
python3 -c "import earshot" 2>/dev/null || pip install -q "git+https://github.com/Leonxlnx/earshot.git"
python3 tools/earshot_library.py work/sfx-library/earshot
cd .claude/skills/real-sfx
python3 scripts/setup.py add-library earshot "$(cd ../../.. && pwd)/work/sfx-library/earshot" --tier main --index
python3 scripts/setup.py check
