# Графика мода (спрайты, анимации, иконки)

Factorio — чисто 2D-игра: все ассеты это спрайт-листы (наборы кадров в PNG).
Сам Wube делает графику из 3D-моделей в Blender и рендерит в спрайты — такой же
пайплайн рекомендуется и для модов.

## Обязательные файлы для шаблона
Чтобы мод полностью загружался, положи сюда:
- `icons/example-item.png` — 64×64, `icon_mipmaps = 4`
- `tech/example-technology.png` — 256×256, `icon_mipmaps = 4`
- (если включишь example-machine) `entity/example-machine/*.png` + `hr-*` версии (2×, `scale = 0.5`)

## Конвенции (см. docs/factorio-2.0-research.md, раздел 8)
- `icon_size` обязателен везде, где задаёшь иконку.
- HR-графика: файл в 2× размере + `scale = 0.5`. NR: `scale = 1`.
- Лимиты: NR до 2048 px на сторону, HR до 4096 px. Больше — режь на `stripes`.
- 1 тайл = 32 px (NR) / 64 px (HR). `shift` в тайлах (`util.by_pixel`).
- Тень — отдельный спрайт с `draw_as_shadow = true` (чёрный + прозрачный).
- Анимация: `frame_count`, `line_length` (кадров в строке), `direction_count` (1/4/8/16/32/64).

## Пайплайн Blender (3D -> спрайт)
1. Модель в Blender, ортографическая камера под «factorio-перспективу» (~45°, вертикальный сжат).
2. Для направлений/анимации вращай empty-родителя камеры (напр. 22.5° × 16) и рендерь кадры.
3. Тень рендерь отдельно: shadow-catcher plane (Object Properties → Visibility → Shadow Catcher).
4. Склейка в спрайт-лист: аддон **Spritify** (github.com/jmattspartacus/blender_spritify)
   либо ImageMagick: `magick "Input/*.png" -background none -tile 8x8 -geometry +0+0 sheet.png`.
5. Масштаб: 1 юнит Blender = 32 px (NR) / 64 px (HR). Для HR 8×8 тайлов — выход камеры 512×512.
6. При смене спрайт-листов удали crop-cache Factorio, иначе покажет старый кадр.
