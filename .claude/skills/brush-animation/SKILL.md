---
name: brush-animation
description: Рисует и анимирует сцены «как от руки» — акварель, тушь, карандаш, маркер, штриховка — кодом через библиотеку p5.brush (github.com/acamposuribe/p5.brush, MIT) на p5.js. Пейзажи-акварели (горы слоями, солнце, птицы), птицы и звери тушью, цветы, иллюстрации для рилсов и мультфильмов, персонажи на плотной подложке с акварельной тенью. Рендер кадров в Chrome → mp4. Используй, когда просят «анимацию от руки», «акварель», «как рисунок кистью», «p5.brush», «иллюстрацию для видео», «рисованный мультик», или называют brush-animation.
---

# Brush Animation — акварель и тушь кодом (p5.brush)

Источник приёма: рилс @viktoririi «Claude рисует анимации от руки» — Claude + библиотека p5.brush (MIT, лицензию можно использовать в личных и коммерческих проектах).

Пользователь не программист: пиши по-русски, коротко, код не показывай.

## Установка (в папке проекта)
```
npm init -y && npm install p5.brush puppeteer-core
```
p5.brush 3.x тянет p5 2.x сам (peer). Скрипты: `node_modules/p5/lib/p5.min.js`, затем `node_modules/p5.brush/dist/p5.brush.js` (глобальный `brush`).

## Как рисовать
- `createCanvas(1080,1920,WEBGL)` — центр координат в середине (x −540…540, y −960…960). `randomSeed()/noiseSeed()` — одинаковый рисунок при каждом рендере.
- `brush.scaleBrushes(2–3)` для 1080×1920.
- Акварель: `brush.noStroke(); brush.fill(цвет, прозрачность 40–90); brush.rect/circle/polygon/beginShape…endShape`. Горы — слои `beginShape` с `sin+noise` по x, от светлого к тёмному.
- Линии: `brush.set('pen'|'HB'|'2B'|'marker'|'charcoal'|'rotring', цвет, толщина)`, `brush.line/arc/circle`; штриховка `brush.hatch(шаг, угол)`.
- **Персонажи**: акварель полупрозрачна — сначала плотная подложка обычным p5 (`fill()`+`beginShape`), потом акварельная тень и контур кистью поверх, черты лица — обычным p5 крупно. Пример: `template/example.html` (Кемелевич в тобе), картинка `template/example.jpg`.
- Анимация: p5.brush медленный (секунды на кадр) — рисуй фон один раз в `p5.Graphics` (`brush.load(pg)`), а двигай только персонажа/птиц/камеру; или рендери кадры по одному (`render(t)` → скриншот), как в `motion-graphic`.

## Рендер
`node template/shot.mjs файл.html кадр.jpg` — один кадр (Chrome `/usr/bin/google-chrome`, флаги swiftshader). Для видео — цикл по t и `ffmpeg -framerate 30 -i f_%05d.jpg`.

## Сдача
`output/<имя>.mp4` < 90 МБ, коммит только `output/`.
