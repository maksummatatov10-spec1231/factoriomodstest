# factoriomodstest

Репозиторий для разработки модов на **Factorio 2.0** (цикл 2.0.0 → 2.0.76, дополнение Space Age).
Здесь собрана исследовательская база по игре/обновлениям/моддингу и стартовый каркас мода.

## Что внутри
- [`docs/factorio-2.0-research.md`](docs/factorio-2.0-research.md) — **главный справочник**:
  хронология обновлений 2.0.0→2.0.76, механики игры, документация по моддингу, графика/спрайты,
  3D-пайплайн через Blender, инструменты и пошаговый план создания модов.
- [`mod-template/`](mod-template/) — готовый каркас мода (info.json, data.lua, control.lua,
  settings.lua, locale, prototypes, graphics, changelog.txt). Добавь две иконки (см. `mod-template/graphics/README.md`)
  и мод загружается.

## Готовые моды

### `mods/fish-furnace/` — Рыбная печка (готово к установке)
Печь, сложенная из рыб: топится любым топливом как каменная печка, но плавит руду **в 4 раза быстрее**.
- Крафт: **50 рыб → 1 печка** (и в сборщике, и вручную игроком).
- Открывается технологией **«Рыбная печка»** за 1 красную науку (automation-science-pack).
- Кастомная HD-графика: тело печки с рыбьими плавниками/чешуёй/глазами и **12-кадровая анимация огня** (нагрев).
- Структура: `mods/<имя-мода>/` (исходники) + `mods/<имя-мода>/releases/<имя-мода>_версия.zip` (собранный мод).
- Готовый релиз: **`mods/fish-furnace/releases/fish-furnace_1.0.0.zip`** (кидай в папку `mods/` Factorio и включай в игре).
- Исходники и генератор спрайтов: `mods/fish-furnace/` + `build_sprites.py` (сам собирает zip в `releases/`).

> Каждый новый мод кладётся по тому же шаблону: `mods/<имя-мода>/{info.json,data.lua,...,releases/<имя-мода>_версия.zip}`.

## Быстрый старт
1. Прочитай `docs/factorio-2.0-research.md` (разделы 5–11 — основа моддинга).
2. Скопируй `mod-template/` под свой мод, переимени папку и поле `name` в `info.json`.
3. Поставь инструменты: **FMTK** (расширение VSCode) + **luacheck** + **Lua Language Server**.
4. Добавь графику (Blender → спрайт-лист, см. раздел 9 справочника).
5. Отлаживай через FMTK, смотри `~/factorio/factorio-current.log`.
6. Упакуй в zip `name_version` и выложи на https://mods.factorio.com.

## Полезные ссылки
- Prototype Docs: https://lua-api.factorio.com/latest/prototype-docs.html
- Runtime Docs: https://lua-api.factorio.com/latest/runtime-api.html
- Wiki Modding: https://wiki.factorio.com/Modding
- factorio-data (изменения прототипов): https://github.com/wube/factorio-data

---
*Репозиторий пустой на старте — наполняется по мере разработки модов.*
