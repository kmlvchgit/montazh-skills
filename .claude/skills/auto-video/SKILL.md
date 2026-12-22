---
name: auto-video
description: Быстро собирает вертикальный ролик из текста одной командой через MoneyPrinterTurbo (github.com/harry0703/MoneyPrinterTurbo, MIT) — нарезка стоковых клипов (Pexels/Pixabay, бесплатные ключи) или своих видео под голос пользователя, субтитры, музыка. Сценарий пишет Claude сам, голос — запись пользователя (не синтез). Используй, когда просят «быстрый ролик из текста», «видео из темы одной командой», «нарежь стоки под мой голос», «как MoneyPrinter», «авто-видео», или называют auto-video.
---

# Auto Video — ролик из текста одной командой

Пользователь не программист: пиши по-русски, коротко, код не показывай.

## Установка (один раз за сессию)
`bash tools/mpt-setup.sh` — клонирует MoneyPrinterTurbo в `work/mpt`, ставит зависимости в `work/mpt/.venv`, создаёт `config.toml`. Проверено 30.11.2026: ролик 12 с из своего голоса и своего видео собрался за 49,8 с.

## Что нужно
- **Текст**: пишешь сам (Claude), язык пользователя. Передаётся `--video-script`.
- **Голос**: запись пользователя → почистить (как в `paper-steps`) → `--custom-audio-file`. Синтез Edge TTS требует сеть к speech.platform.bing.com (в окружении не открыт) — без просьбы не используй.
- **Видео-материал**, одно из:
  - свои клипы пользователя: `--video-source local --video-materials путь1,путь2`;
  - стоки Pexels: бесплатный ключ с pexels.com/api → в `work/mpt/config.toml` `pexels_api_keys = ["…"]` (ключ просить через защищённую форму, не в чате); нужны хосты api.pexels.com и videos.pexels.com в сети окружения.

## Команда
```
cd work/mpt && . .venv/bin/activate && python cli.py \
  --video-script "ТЕКСТ" --custom-audio-file ГОЛОС.mp3 \
  --video-source local --video-materials КЛИПЫ \
  --video-aspect 9:16 --bgm-type none --no-subtitle-enabled
```
Готовое видео — путь в `result.videos` вывода. Субтитры: встроенные идут от Edge TTS; для своего голоса лучше наложить свои по словам (`../motion-graphic/template/scripts/words.py`) или сдать без субтитров. Звуки — через `real-sfx`.

## Сдача
Скопировать в `output/<имя>.mp4` (< 90 МБ), коммит только `output/`.
