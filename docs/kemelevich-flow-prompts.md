# Кемелевич — промпты для Google Flow (стиль Pixar)

Порядок: сначала шаг 0 (персонаж), потом сцены 1–5 с шагом 0 как «ингредиентом» (Ingredients) — так лицо и одежда не меняются.
Формат кадра: 9:16. Модель картинок: Nano Banana Pro (как в рилсе @ivan, 24.11).

## Общий блок (вставлять в начало каждого промпта)
```
Pixar-style 3D animated feature film still, vertical 9:16. Kemelevich: a 19-year-old Kazakh young man, 180 cm tall, athletic muscular build, warm friendly face, short dark hair, light stubble, big expressive eyes. He always wears a long white ankle-length Arab thobe and a white ghutra (headscarf) held by a black agal cord, brown leather sandals. Soft cinematic lighting, rich color, subsurface skin scattering, detailed fabric, shallow depth of field. No text, no watermark, no logos.
```

## Шаг 0 — лист персонажа
```
[общий блок] Character turnaround sheet on a clean warm-beige studio background: front view, side view, three-quarter view, and a row of four expressions (smile, surprise, focus, laughing). Full body, same outfit in every view.
```
Выберите лучший результат и добавьте его как Ingredient ко всем сценам ниже.

## Сцена 1 — утро
```
[общий блок] Morning in a bright modern bedroom, sunlight through the window, Kemelevich just woke up sitting on the edge of the bed, stretching, an iPad on the nightstand, cozy and optimistic mood.
```
## Сцена 2 — дорога
```
[общий блок] Kemelevich walking on a sunny city street at golden hour, confident smile, backpack over one shoulder, warm light, pedestrians softly blurred behind him, Mecca skyline with the Abraj Al-Bait clock tower in the far background.
```
## Сцена 3 — работа
```
[общий блок] Kemelevich sitting in a cozy café with an iPad on the table, the screen glowing softly on his face, a cup of tea, focused and happy, warm interior lights, window with street view.
```
## Сцена 4 — вечер, план
```
[общий блок] Kemelevich on a rooftop terrace at sunset with a notebook and iPad, looking at the horizon thoughtfully, orange and purple sky, calm determined mood.
```
## Сцена 5 — хук в камеру
```
[общий блок] Close-up portrait of Kemelevich looking straight into the camera with a confident half-smile, as if about to speak, soft rim light, blurred warm background.
```

## Оживление (вкладка «Видео», режим «Кадры»)
Начальный кадр — картинка сцены. Промпт движения (для всех, заменить действие):
```
Slow cinematic push-in. Kemelevich blinks, smiles slightly and [turns his head toward the camera / lifts the iPad / takes a step forward]. Subtle cloth and breathing movement, stable face and outfit, no morphing.
```
Из рилса (экран 24.11): видео Omni 1.2 Flash, 720p, 10 сек, стоимость на экране — 30 бонусов; картинки Nano Banana Pro — 0 бонусов. Ваш счётчик бонусов смотрите в Flow.

## Дальше
Присылаете сгенерированные картинки и клипы → монтаж: голос, титры (скилл nurserik-studio-hook или paper-steps), звуки (real-sfx).
