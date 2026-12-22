#!/usr/bin/env bash
# Ставит MoneyPrinterTurbo (MIT) в work/mpt для скилла auto-video. Один раз за сессию.
set -e
cd "$(dirname "$0")/.."
[ -d work/mpt ] || git clone -q --depth 1 https://github.com/harry0703/MoneyPrinterTurbo.git work/mpt
cd work/mpt
[ -d .venv ] || python3 -m venv .venv
. .venv/bin/activate
pip install -q -r requirements.txt
[ -f config.toml ] || cp config.example.toml config.toml
python cli.py --help >/dev/null && echo "MoneyPrinterTurbo готов: work/mpt"
