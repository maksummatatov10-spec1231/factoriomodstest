# Исследование Factorio 2.0 → 2.0.76: обновления, игра, моддинг, графика и 3D-модели

> Сводный материал для подготовки к созданию модов на Factorio. Собран из официальных
> источников (lua-api.factorio.com, wiki.factorio.com, forums.factorio.com, factorio.com,
> Steam-новости) и сообщественных (Reddit r/factorio, Holy.gg, Steam-обсуждения).
> Диапазон: **Factorio 2.0.0 (октябрь 2024, релиз Space Age) → 2.0.76 (стабильный, март 2026)**.
> Также дан краткий контекст ветки 2.1.x (она уже пошла после 2.0.76).

---

## 0. Краткое резюме (что важно вынести в голове)

- **Factorio 2.0** — это не просто патч, а крупнейшее обновление движка + дополнение **Space Age**
  (платное DLC), вышедшее в октябре 2024. Оно добавило межпланетные полёты, систему **качества
  (Quality)** из 5 уровней, 4 новые планеты, космические платформы, переработку жидкостей, порчу
  (spoilage), ресайклинг, возвышенные рельсы и многое другое.
- **Версии 2.0.x** (2.0.0 → 2.0.76) — это длинный цикл экспериментальных и стабильных патчей,
  где постепенно допиливались планеты (Fulgora, Aquilo появились чуть позже старта), баланс,
  багфиксы и **множество моддинг-API** (новые прототипы, graphics_set, feature_flags и т.д.).
- **Сам Factorio — чисто 2D-игра** (движок на C++ + Allegro, спрайты в атласах). Но **вся графика
  делается из 3D-моделей в Blender** и рендерится в спрайт-листы. То есть «3D-модели» в твоём
  запросе — это рабочий процесс создания ассетов, а не 3D внутри игры.
- Моддинг делится на две независимые фазы: **data stage** (описание прототипов, Lua-состояние
  уничтожается после загрузки) и **control stage** (рантайм-скрипты `control.lua`, события).
- Графический «контракт»: `icon_size` обязателен, HR-графика = `scale = 0.5` и до 4096 px на сторону,
  обычная = `scale = 1` и до 2048 px; тень рендерится отдельным спрайтом.

---

## 1. Что такое Factorio 2.0 и дополнение Space Age

Factorio — экономическая стратегия-песочница про постройку автоматизированных заводов на инопланетной
планете. Версия **2.0** (октябрь 2024) одновременно:
1. Обновила базовый движок и базовую игру (бесплатно для всех владельцев).
2. Вывела платное дополнение **Space Age**, которое кардинально расширило игру.

### Главные механики, появившиеся в 2.0 / Space Age

| Механика | Что это | Значение для моддера |
|---|---|---|
| **Quality (качество)** | 5 уровней: normal → uncommon → rare → epic → legendary. Бонусы к характеристикам предметов, сущностей, оборудования, амуниции. | Новый прототип `quality`, поля `quality_affects_*`, качество модулей, тинты качества. Почти всё можно сделать «качественным». |
| **Планеты** | Nauvis (база) + Vulcanus (вулканы/криогеника), Fulgora (молнии/электромагнетизм), Gleba (биома/порча), Aquilo (холод/криогеника). | Новые прототипы `planet`, `space-connection`, `space-location`, `surface-property`. Свои планеты делаются через них. |
| **Космические платформы** | Двигаются на тягачах (thrusters), собирают астероиды, перерабатывают их, шлют груз на посадочные площадки (landing pads) через cargo pods. | Прототипы `space-platform-hub`, `cargo-pod`, `cargo-landing-pad`, `cargo-bay`, `asteroid`, `asteroid-collector`, `thruster`, `space-platform-starter-pack`. |
| **Возвышенные рельсы (elevated rails)** | Рампы, опоры, куски рельсов над землёй для развязок. | Новые сущности `rail-ramp`, `rail-support`, elevated-варианты рельсов; `selection_priority`. |
| **Переработка жидкостей** | Полный перепис системы жидкостей: предсказуемое поведение, junction/pipe, вместимость вагонов 25k→50k. | `FluidBox`, `PipeConnectionDefinition` (переделаны в 2.0), `connection_type`, `linked`. |
| **Порча (spoilage)** | Био-продукты портятся со временем. | Поля `spoil_result`, `spoil_ticks`, `spoil_to_trigger_result`, `spoil_quality_*`. |
| **Ресайклинг (recycling)** | Ресайклер возвращает ингредиенты из предметов (с учётом качества). | Категория рецептов `recycling`; в 2.1 вынесен в отдельный мод `recycler`. |
| **Новые крафт-машины** | Foundry (расплав металла), Electromagnetic plant, Biochamber, Agricultural tower (Gleba), Cryogenic plant, Fusion reactor (термояд). | Готовые прототипы-примеры для своих машин. |
| **Комбинаторы** | Decider стал с несколькими условиями/выводами; добавлен Selector combinator (индексация/обработка сигналов, в 2.1 — режим «Time»). | `decider-combinator`, `selector-combinator`, `constant-combinator`. |
| **Параметризованные блюпринты** | Блюпринты с настраиваемыми параметрами. | `parameter = true` у прототипов; параметры в блюпринтах. |
| **Factoriopedia** | Внутриигровая энциклопедия предметов/рецептов/планет. | Поля `factoriopedia_*`, `custom_tooltip_fields`, симуляции `factoriopedia_simulation`. |
| **Более быстрые ремни, стак предметов на ремне** | Улучшенная логистика. | Поля `belt`/`underground-belt`/`splitter`, стаки. |
| **Новые враги** | Pentapods (Gleba), Stompers, Strafers, Wrigglers; твидженные битеры/спиттеры. | Прототипы `unit`, `spider-unit`, `unit-spawner`, параметры атаки. |
| **Lightning / погода** | Молнии на Fulgora, погодные эффекты, fog shader. | `FogEffectProperties`, `lightning`-аттракторы. |
| **Quality-зависимые размеры** | В 2.1: размер инвентаря вагонов/баков/etc растёт с качеством. | `quality_affects_inventory_size`, `quality_affects_module_slots`. |

---

## 2. Полная хронология обновлений 2.0.0 → 2.0.76

> Примечание по версионированию: новые версии выходят сначала как **experimental**, потом
> продвигаются в **stable**. Ветка 2.0.x тянулась с октября 2024 по март 2026.

### 2.0.0 — релиз Factorio 2.0 + Space Age (октябрь 2024)
Базовый релиз цикла. Включил ядро 2.0 (улучшения движка, качество, возвышенные рельсы, переработку
жидкостей, порчу, ресайклинг, комбинаторы, параметризованные блюпринты, Factoriopedia, новые машины,
行星ы Vulcanus/Gleba и космоплатформы). Фундамент для всего остального цикла.

### Ключевые промежуточные патчи (выжимка из официальных патчноутов)

| Версия | Дата (примерно) | Главное |
|---|---|---|
| **2.0.7** | окт 2024 | Добавлены планеты **Fulgora** (электромагнетизм) и **Aquilo** (криогеника); введена система **quality**; возвышенные рельсы (рампы/опоры); настройка «No enemies»; cargo pods; вместимость жидкостных вагонов 25k→50k; здоровье гнёзд битеров растёт с эволюцией; **огромный блок моддинг-API** (см. ниже). |
| **2.0.8** | окт 2024 | Багфиксы (краши при смене комбинаторов, платформах без тяги, загрузке 1.0→2.0). |
| **2.0.12** | ноя 2024 | Исправления параметризации блюпринтов (отрицательные числа, fluid-параметры); фиксы инсертеров/roboports. |
| **2.0.14** | ноя 2024 | Cargo landing pad, статистика ресайкла;downscaling спрайтов 0.5–1×; опция «отключить анимированные призраки» (производительность); линейная интерполяция аудио. |
| **2.0.18** | дек 2024 | GUI cargo landing pad / space platform hub на малых разрешениях; «Drive Remotely» отключён на призраках. |
| **2.0.21** | дек 2024 | Генерация Space Age теперь уважает кастомные стартовые позиции (кроме Nauvis). |
| **2.0.23** | ноя 2024 | Возвращён Sandbox-сценарий; улучшен god-контроллер; ошибка при запуске ракеты на полную платформу. |
| **2.0.24** | дек 2024 | Фиксы production-entity-list, краши с роботами/вагонами. |
| **2.0.25** | дек 2024 | Ядерный реактор греет плитки дальше, чем сущности (фикс); **UTF-8 обязателен для всех текстовых файлов мода — ANSI больше не грузится**; `InserterPrototype::starting_distance`. |
| **2.0.26** | дек 2024 | Вопросник Sandbox; Space Age моды больше не считаются «has mods» в браузере серверов; AZERTY-фикс redo. |
| **2.0.27** | дек 2024 | Баланс врагов Gleba (wrigglers, stompers, strafers, egg rafts). |
| **2.0.30** | янв 2025 | Lightning-аттракторы дают full-health предметы; порядок ресайкла скрэпа. |
| **2.0.33** | фев 2025 | Ачивки pentapod; asteroid collector и качество. |
| **2.0.38** | мар 2025 | Авто-запрос материалов платформы не требует нестроящихся призраков; **минимальный размер спрайт-атласа 4096** даже на medium. |
| **2.0.41** | мар 2025 | Фиксы spidertron-призраков, deconstruction planner, краш блюпринта hub. |
| **2.0.43** | апр 2025 | Undo смены цели апгрейда; freeplay-описание. |
| **2.0.44** | апр 2025 | Декали маскируются водой (при Space Age); `FusionReactorPrototype::target_temperature`; `RocketSiloPrototype::can_launch_without_landing_pads`. |
| **2.0.46** | апр 2025 | Фильтр «Space Age» в Mod Portal; теги «planets»/«character»; режим вождения «heading» (машины/танки привязываются к 8 направлениям). **Моддинг:** `CarPrototype::rotation_snap_angle`, `related_to_fight_achievements`, `LuaTransportLine::total_segment_length`, `LuaPlayer::zoom`/`zoom_limits`. |
| **2.0.52** | май 2025 | Краш при уничтожении персонажа на платформе; рендер corpses без графики. |
| **2.0.69** | осень 2025 | NaN-энергия роботов от surface properties; апгрейд underground-рельсов в блюпринте; super-force-building. |
| **2.0.74** | зима 2025/26 | rocket launch products в модованном Space Age при ручном запуске; призраки rocket silo; варнинг зависимостей в Mods GUI. |
| **2.0.76** | фев 2026 (stable — мар 2026) | Фиксы: предметы без rocket-launch-products не запускались вручную; asteroid collectors зависали в расчётах; звук двери cargo wagon; платформа запрашивала на 1 предмет больше; курсор в Space Map при controller-методе. **Scripting:** `LuaEntityPrototype::reversing_power_modifier`. |

### Контекст: ветка 2.1.x (пошла после 2.0.76)
После 2.0.76 Wube начала выпускать **2.1.x** (2.1.0, 2.1.7, 2.1.13…) — это «минорные доработки»,
а не гигантский контент-дроп. Из заметного для моддера в 2.1: отдельный мод `recycler` (качество стало
рекомендацией, не жёсткой зависимостью Space Age), `expansion` feature flag, `TechnologyPrototype`/
`LabPrototype` принимают любой предмет как ингредиент исследования, лимит collision-layer 55→256,
модификатор зависимости `+` (опционально рекомендуемый), таймерный режим Selector-комбинатора,
качество-зависимые размеры инвентарей/баков/вагонов/локомотивов. **Фокус исследования — 2.0.0…2.0.76**,
но для новых модов ориентируйся на `factorio_version >= 2.0` и проверяй 2.1-поля опционально.

---

## 3. Основы игры (механики 2.0), которые важно знать моддеру

Чтобы делать уместные моды, надо понимать «язык» игры:

- **Tiles / сетка**: мир — квадратная сетка. 1 тайл = **32 px** (normal) или **64 px** (HR). Все
  `shift`, `collision_box`, `selection_box` измеряются в тайлах (`{{-0.5,-0.5},{0.5,0.5}}` = 1×1 тайл).
- **Качество (Quality)**: 5 уровней. Влияет на `max_health`, `energy`, `speed`, `module` слоты, размер
  инвентаря (2.1). Делается через прототип `quality` и поля `quality_affects_*`.
- **Планеты и поверхности (surfaces)**: каждая планета — отдельная `surface` с `surface-property`
  (температура, давление, гравитация, загрязнение). Космоплатформы — особые поверхности-орбиты.
- **Космоплатформы**: собираются из `space-platform-hub` + модулей; летают по `space-connection`;
  `thruster` даёт тягу; `asteroid-collector` собирает астероиды; `cargo-pod` шлёт груз на `cargo-landing-pad`.
- **Жидкости**: `FluidBox` с `pipe_connections` (переделаны в 2.0: `connection_type`, `flow_direction`,
  `linked`, `linked_connection_id`). `heat_buffer`/`heat_energy_source` для термальных сетей.
- **Порча**: `spoil_ticks` + `spoil_result`. Био-предметы исчезают/превращаются.
- **Ресайклинг**: рецепты категории `recycling` возвращают ингредиенты (с потерями по качеству).
- **Комбинаторы**: сигнальная сеть. `decider-combinator` (условия/выводы), `selector-combinator`
  (индексация/время), `constant-combinator`, `arithmetic-combinator`.
- **Блюпринты**: параметризуемые (`parameter = true`), drag-строительство, super-force-build.
- **Враги**: `unit`/`spider-unit` с `attack_parameters`, `run_animation`, `dying_explosion`;
  `unit-spawner` с эволюцией.

---

## 4. Документация и экосистема моддинга

Официальные и ключевые источники (все рабочие):
- **Prototype API docs** — https://lua-api.factorio.com/latest/prototype-docs.html (все типы прототипов и их свойства).
- **Runtime API docs** — https://lua-api.factorio.com/latest/runtime-api.html (классы `LuaEntity`, `LuaSurface`, события).
- **Data lifecycle** — https://lua-api.factorio.com/latest/auxiliary/data-lifecycle.html (как грузится мод).
- **Wiki: Modding** — https://wiki.factorio.com/Modding (структура мода, туториалы).
- **Wiki: Tutorial:Modding tutorial (Gangsir)** — https://wiki.factorio.com/Tutorial:Modding_tutorial/Gangsir.
- **Форумы** — https://forums.factorio.com (раздел Modding discussion, куча гайдов по спрайтам).
- **GitHub wube/factorio-data** — https://github.com/wube/factorio-data (трекает изменения Lua-прототипов между релизами; незаменимо для миграций).
- **Mod Portal** — https://mods.factorio.com (публикация, зависимости, теги).
- **FFF-блог (Albert, арт)** — https://factorio.com/blog/author/Albert (как делается графика/3D).

---

## 5. Анатомия мода и жизненный цикл данных (data lifecycle)

### 5.1 Структура папки мода
```
MyMod_1.0.0/                 <- имя_мода_версия (версия опциональна, но должна совпадать с info.json)
├── info.json                <- ОБЯЗАТЕЛЬНО: метаданные мода
├── data.lua                 <- прототипы (свои новые)
├── data-updates.lua         <- правка прототипов ДРУГИХ модов
├── data-final-fixes.lua     <- финальные правки всех прототипов
├── settings.lua             <- настройки мода (до старта игры)
├── control.lua              <- рантайм-логика (события во время игры)
├── locale/
│   └── en/                  <- переводы (item.cfg, entity.cfg, technology.cfg, config.cfg)
├── prototypes/              <- удобно раскладывать data.lua по файлам и require-ить
├── graphics/                <- спрайты, иконки, анимации
│   ├── icons/
│   └── entity/
├── sound/                   <- звуки
├── migrations/              <- миграции старых сохранений
├── thumbnail.png            <- картинка мода в Mod Portal (размер ~144x144, 1:1)
└── changelog.txt            <- история версий (строгий формат, показывается в игре)
```

### 5.2 `info.json` (пример)
```json
{
  "name": "my-mod",
  "version": "1.0.0",
  "title": "My Mod",
  "author": "your-name",
  "contact": "you@example.com",
  "homepage": "https://github.com/you/my-mod",
  "description": "Что делает мод.",
  "factorio_version": "2.0",
  "dependencies": [
    "base >= 2.0.0",
    "? space-age >= 2.0.0",
    "? quality >= 2.0.0",
    "! incompatible-mod"
  ]
}
```
- `factorio_version` — строка вида `"2.0"` (major.minor). Для совместимости с 2.0–2.1 пиши `"2.0"`.
- Зависимости: `base` (всегда), `? mod` (опционально), `! mod` (несовместимо),
  `>=`/`~>`/`>` — ограничения версий. Для Space Age зависимостей используй `? space-age`.

### 5.3 Жизненный цикл (data lifecycle) — самое важное
Factorio сортирует моды по зависимостям, затем грузит в 3 раунда на каждой стадии. **После каждой
стадии Lua-состояние уничтожается** — переменные и функции НЕ переносятся между стадиями.

1. **Settings stage**: `settings.lua` → `settings-updates.lua` → `settings-final-fixes.lua`.
   Определяет настройки (config), видимые до старта. Нет игрового инстанса.
2. **Prototype (data) stage**: `data.lua` → `data-updates.lua` → `data-final-fixes.lua`.
   Создаёт/меняет всё, что «существует» в игре. Три раунда позволяют менять прототипы других модов
   без зависимости от порядка загрузки. Глобальная переменная `settings` доступна (стартовые настройки),
   но сами настройки уже нельзя менять. В конце — все прототипы собраны, игра идёт в главное меню.
3. **Control stage**: `control.lua` грузится в собственном Lua-инстансе мода (своё `global`).
   Реагирует на события (`script.on_event`, `on_init`, `on_load`, `on_configuration_changed`).
   Чтобы увидеть правки `control.lua` — достаточно перезагрузить/рестартнуть сейв (не всю игру).

**Правило трёх раундов**: правь чужой прототип в `data-updates.lua`/`data-final-fixes.lua`, иначе
получишь `nil`, если тот мод загрузится позже. Локальные переменные в `control.lua` — только `local`
(иначе мод сломается в мультиплеере).

### 5.4 Миграции
При смене версии мода/игры: сначала JSON-миграции (переименование прототипов), затем Lua-миграции
(правка состояния игры). Это важно, чтобы старые сейвы не сломались.

---

## 6. Prototype API (data stage)

Прототипы добавляются через `data:extend({...})` или правкой `data.raw["type"]["name"]`.

```lua
-- data.lua
local fireArmor = table.deepcopy(data.raw["armor"]["heavy-armor"])
fireArmor.name = "fire-armor"
fireArmor.resistances = {{type="fire", decrease=0, percent=100}}
data:extend{fireArmor, {
  type = "recipe",
  name = "fire-armor",
  enabled = true,
  energy_required = 8,
  ingredients = {{type="item", name="copper-plate", amount=200}},
  results = {{type="item", name="fire-armor", amount=1}}
}}
```

Основные типы (важные для модов):
- **items**: `item`, `ammo`, `tool`, `module`, `capsule`, `armor`, `item-with-entity-data`, `item-with-quality`.
- **recipes**: `recipe` (категории, ингредиенты, результаты, `energy_required`, `enabled`).
- **entities**: `assembling-machine`, `furnace`, `mining-drill`, `inserter`, `transport-belt`,
  `underground-belt`, `splitter`, `container`, `storage-tank`, `boiler`, `generator`, `solar-panel`,
  `accumulator`, `beacon`, `lab`, `turret`, `electric-pole`, `pipe`, `rail`, `locomotive`, `cargo-wagon`,
  `car`, `tank`, `spider-vehicle`, `rocket-silo`, `unit`, `unit-spawner`, `character`, `plant`,
  и новые 2.0: `planet`, `space-connection`, `space-location`, `space-platform-hub`, `cargo-landing-pad`,
  `cargo-bay`, `asteroid`, `asteroid-collector`, `thruster`, `quality`, `agricultural-tower`, `foundry`,
  `fusion-reactor`, `electromagnetic-plant`, `biochamber`, `cryogenic-plant`, `display-panel`,
  `rail-ramp`, `rail-support`, `capture-robot`.
- **technologies**: `technology` (effects, prerequisites, `unit` с ингредиентами-науками).
- **graphics**: `sprite`, `animation`, `sound`, `smoke`, `particle`, `corpse`, `sticker`.
- **misc**: `damage-type`, `equipment`, `equipment-grid`, `mod-data`, `surface-property`,
  `collision-layer`, `recipe-category`, `item-subgroup`, `item-group`.

Новое в 2.0 для моддинга (выжимка из патчноутов):
- Глобальные `feature_flags` на стадиях settings/prototype (проверяй `feature_flags["expansion"]` и т.п.).
- `allowed_module_categories` у beacon/crafting-machine/lab/mining-drill/recipe.
- Перенос графики в `graphics_set` (Beacon, CraftingMachine, Accumulator `chargable_graphics`,
  Beam, Turret) — вместо разрозненных полей.
- `selection_priority` вместо дедукции из collision mask.
- `PipeConnectionDefinition` переделан: `connection_type`, `flow_direction`, `linked`, `linked_connection_id`.
- `weight` у `ItemPrototype` (вес для ракет/платформ), `spoil_*` поля.
- `CarPrototype::rotation_snap_angle`, `InserterPrototype::starting_distance`.
- Прототипы качества и множество `quality_affects_*` полей.

---

## 7. Runtime API (control stage)

`control.lua` пишется на Lua, реагирует на события:
```lua
script.on_init(function() global.foo = {} end)
script.on_event(defines.events.on_built_entity, function(e)
  local ent = e.created_entity
  if ent and ent.valid and ent.name == "my-machine" then
    -- логика
  end
end)
script.on_event(defines.events.on_tick, function() end)
```
Ключевые классы: `LuaEntity`, `LuaSurface`, `LuaForce`, `LuaPlayer`, `LuaInventory`, `LuaItemStack`,
`LuaTechnology`, `LuaGui` (кастомные GUI), `LuaRendering` (рисование в мире), `LuaEquipment`,
`LuaPrototype`/`LuaEntityPrototype`. События: `on_built_entity`, `on_entity_died`, `on_research_finished`,
`on_train_changed_state`, `on_rocket_launched`, `on_surface_created`, `on_gui_click` и сотни других.

Для GUI используй `LuaGuiElement` (flow, frame, button, sprite-button, textfield, choose-elem-button).
Для отладки — `log()`, `game.print()`, и FMTK-отладчик (см. раздел 10).

---

## 8. Графика: спрайты, анимации, слои, HR-версии

Factorio грузит все спрайты в **атласы** (текстуры). Есть строгие конвенции.

### 8.1 Базовый спрайт (пример из wiki)
```lua
picture = {
  layers = {
    {
      filename = "__base__/graphics/entity/wooden-chest/wooden-chest.png",
      priority = "extra-high",
      width = 62, height = 72,
      shift = util.by_pixel(0.5, -2),
      scale = 0.5
    },
    {
      filename = ".../wooden-chest-shadow.png",
      priority = "extra-high",
      width = 104, height = 40,
      shift = util.by_pixel(10, 6.5),
      draw_as_shadow = true,
      scale = 0.5
    }
  }
}
```

### 8.2 Железные правила
- **`icon_size` обязателен** везде, где задаёшь иконку (иначе ошибка загрузки). Типично:
  предметы/рецепты/сущности = **64** (раньше 32, в 2.0 стандарт 64), категории = 64, технологии = 128.
  Для иконок ещё `icon_mipmaps` (mipmap-уровни для резкости при масштабе).
- **HR vs NR**: высокое разрешение (`hr_version`) = файл в 2× размере + `scale = 0.5`.
  Обычное (`scale = 1`) — базовый. `scale = 0.5` означает «в 2 раза больше пикселей на тайл».
- **Лимиты размера**: обычное разрешение — до **2048 px** на сторону; высокое — до **4096 px**.
  (с 2.0.38 минимальный атлас 4096 даже на medium). Если спрайт больше — режь на `stripes`.
- **`shift`** — в тайлах (центр-based). Удобно `util.by_pixel(x, y)` — переводит пиксели в тайлы
  (1 тайл = 32 px). `shift` не зависит от scale.
- **`priority`** — порядок загрузки в атлас: `"extra-high"` (мелкие частые спрайты), `"high"`, `"low"`.
- **Слои (`layers`)**: можно комбинировать base + shadow + light + mask. `draw_as_shadow`,
  `draw_as_light`, `apply_runtime_tint`, `blend_mode`, `flags` (`icon`, `light`, ...).
- **Анимация**: `frame_count` (число кадров), `line_length` (кадров в строке спрайт-листа),
  `direction_count` (1, 4, 8, 16, 32, 64 — число направлений), `animation_speed` (кадров/сек при
  скорости 1), `max_advance`, `stripes` (когда один файл слишком большой — несколько файлов-полос).
- **`working_visualisations`**: для машин (assembling-machine и т.п.) — анимация работы поверх базы
  (свет, дым, вращающиеся части). Очень часто используется в модах.
- **`render_layer`** — порядок отрисовки относительно других сущностей.
- **`hr_version`** внутри спрайта: задай `filename`, `width`, `height`, `frame_count`, `line_length`,
  `scale = 0.5` для HR-версии. Если HR не поддерживается (слабая видеокарта) — грузится NR-версия снаружи.

### 8.3 Масштаб и размер спрайт-листа
Формула: один кадр = `width×height` px в файле. Спрайт-лист = `frame_count` кадров,
`line_length` в строке → ширина файла = `width * line_length`, высота = `height * ceil(frame_count/line_length)`.
`scale` определяет, сколько тайлов занимает спрайт на экране (1 тайл = 32 px при scale 1).

---

## 9. 3D-модели и пайплайн рендера (Blender)

**Важно:** в самой игре 3D нет — только 2D-спрайты. Но Wube (и моддеры) делают всю графику из 3D-моделей
в Blender, рендерят нужные ракурсы/кадры и склеивают в спрайт-листы. Это и есть твой «3D-пайплайн».

### 9.1 Подтверждённый процесс (из форумов/Reddit, от самих девов)
1. Модель + текстуры делаются в **Blender**.
2. Камера — **ортографическая (orthographic)**, НО перспектива Factorio «своя»: не настоящая
   изометрия, а смесь ~45° с «сжатием» по вертикали (трэйны визуально сжимаются/растягиваются при
   повороте). Подбери камеру под стиль (есть FFF-посты Albert'а про это).
3. Для анимации/направлений: либо анимируешь модель, либо вращаешь empty-родителя камеры
   (например, по 22.5° на 16 направлений) и рендеришь каждый кадр (`Render Animation`, Ctrl+F12).
4. **Тень** рендерится **отдельным файлом**: shadow-catcher plane (Object Properties → Visibility →
   Shadow Catcher), чёрный + прозрачный, без полутонов. В игре это слой `draw_as_shadow`.
5. Склейка кадров в спрайт-лист: аддон **Spritify** (Blender) либо **ImageMagick** `montage`:
   ```
   magick "Input/*.png" -background none -tile 8x8 -geometry +0+0 spritesheet.png
   ```
6. Масштаб: 1 метр (юнит Blender) = **32 px (NR) / 64 px (HR)**. Для HR 8×8 тайлов — камера
   ortho, выход 512×512.

### 9.2 Полезные аддоны/инструменты
- **Spritify** (Blender addon): https://github.com/jmattspartacus/blender_spritify — бейк спрайт-листов.
- **darkfrei sprite tools** (форумы) — утилиты для нарезки/оптимизации.
- **YuokiTani sprite-sheet-tools** — расчёт shift/scale.
- **ImageMagick** `montage` — склейка и кадрирование альфа-канала.
- **GFX-Shift-Tool** (форумы) — подбор `shift` для спрайтов.
- Шаблоны Blender от моддеров: отдельные view-layers для base color / shadow / water reflection +
  встроенный Python-скрипт под параметры.

### 9.3 Советы из форумов (проверенные)
- Рендерь сущность и тень в **разные файлы** (composition в Blender: два view-layer → два файла).
- «Невидимая» коричневая земля под моделью (Ray Visibility → Camera выключен) даёт цвет снизу и
  блокирует ambient-свет — здание лучше «врастает» в грунт.
- Ambient occlusion + shadow catcher = реалистичная тень.
- Чтобы сравнить цвета с игрой — импортируй спрайт из `__base__` и подбери свет/окраску в Blender.
- Удали crop-cache Factorio при экспериментах с новыми спрайт-листами (иначе игра покажет старый кадр).

---

## 10. Инструменты разработчика

- **FMTK (Factorio Modding Tool Kit)** — расширение VSCode от justarandomgeek + CLI `fmtk`.
  Даёт: отладчик Lua (breakpoints внутри Factorio), Language Server (автодополнение/типы Factorio API),
  управление модами, запуск/профилирование. **Рекомендуется ставить первым делом.**
  (старое имя — `vscode-factoriomod-debug`; ныне объединено в FMTK). Настройка: открой папку `~/.factorio/mods`
  как workspace VSCode, выбери Factorio-установку в статус-баре, добавь конфигурацию «Factorio Mod Debug».
- **Lua Language Server (LuaLS)** + Factorio addon — типизация `defines`, `data`, `LuaEntity` и т.д.
- **luacheck** — линтер. Нужен `.luacheckrc`, который говорит «это глобальные Factorio» (`data`, `game`,
  `script`, `defines`, `util`, `mods`, `settings`, `log`, `table`, `string`, `math` и т.д.), иначе
  будет ругаться на «глобалы». В репозитории уже добавлен пример `.luacheckrc`.
- **Git** — обязательно версионируй мод (у тебя уже есть GitHub-репозиторий).
- **Blender + Spritify** — графика/3D (раздел 9).
- **ImageMagick** — склейка спрайт-листов.
- **factorio-data (GitHub)** — смотри реальные прототипы базы и их изменения между версиями.
- **Логи**: `~/factorio/factorio-current.log` — первое, что смотришь при ошибках загрузки/краше.

---

## 11. Пошаговый план: как я буду делать твои моды

Опираясь на вышеизложенное, вот рабочий процесс, который я предлагаю внедрить в этот репозиторий:

1. **Определяем идею мода** (сценарий). Примеры под 2.0: новый предмет/машина, новая планета,
   новый враг, HD-графика, оверхол баланса, Quality-расширение, космоплатформенный контент.
2. **Каркас**: папка `mod-template/` (уже в репо) — `info.json`, `data.lua`, `control.lua`,
   `settings.lua`, `locale/en`, `graphics/`, `changelog.txt`, `.luacheckrc`. Копируем под конкретный мод.
3. **Прототипы (data stage)**: описываем item/recipe/entity/technology в `data.lua` (свои) и
   `data-final-fixes.lua` (правки базы/других модов). Проверяем поля по lua-api.factorio.com.
4. **Графика**: в Blender модель → ortho-рендер направлений/анимации → Spritify/ImageMagick в
   спрайт-лист → `hr_version` + `scale = 0.5`, отдельная тень. Кладём в `graphics/`.
5. **Рантайм (control.lua)**: логика через события (`on_built_entity`, `on_tick`, GUI и т.д.).
6. **Локализация**: имена/описания в `locale/en/*.cfg` (и другие языки при необходимости).
7. **Отладка**: FMTK в VSCode (breakpoints, логи), `factorio-current.log`.
8. **changelog.txt** + `thumbnail.png`, упаковка (zip `name_version`), публикация на Mod Portal.
9. **Миграции**: при смене версии — `migrations/` чтобы старые сейвы не сломались.

Я (агент) буду: писать Lua-код прототипов и control-логики, генерировать структуру файлов,
готовить описания/локализацию, и при необходимости — создавать концепт-арты/плейсхолдеры графики
(через генерацию изображений) и скрипты для Blender. Сам Blender-рендер и финальную обводку спрайтов
ты делаешь у себя (или я готовлю заготовки), но весь «кодовый» и «конфигурационный» пайплайн — моя зона.

---

## 12. Идеи первых модов / чек-лист

Простые и полезные стартовые моды (хорошо учат весь пайплайн):
- **New item + recipe + technology** (копия Fire Armor из туториала) — база.
- **New assembling machine** с `working_visualisations` и анимацией — графика + data.
- **Quality-твик** — добавить качество своему предмету (`quality_affects_*`).
- **New planet** (прототипы `planet` + `space-connection` + `surface-property`) — продвинутый.
- **HD-ретекстур мод** — замена спрайтов базы через `data.raw[...].animation = {...}` (как Waitex).
- **Enemy pack** — новые `unit`/`spider-unit` с `run_animation` (отлично для 3D→спрайт практики).

Чек-лист перед релизом:
- [ ] `info.json` валиден (name/version/factorio_version/dependencies).
- [ ] Все `icon_size` заданы; HR+NR графика; тени отдельно.
- [ ] `UTF-8` во всех `.lua`/`.cfg` (иначе не загрузится с 2.0.25+).
- [ ] Все переменные в `control.lua` — `local`.
- [ ] Прототипы чужих модов правятся в `data-updates.lua`/`data-final-fixes.lua`.
- [ ] `changelog.txt` в формате; `thumbnail.png` есть.
- [ ] Пройден `luacheck`; мод загружается без ошибок в `factorio-current.log`.
- [ ] Проверено в singleplayer и (если нужно) multiplayer.

---

## 13. Полезные ссылки (источники)

Официальные:
- Prototype Docs: https://lua-api.factorio.com/latest/prototype-docs.html
- Runtime Docs: https://lua-api.factorio.com/latest/runtime-api.html
- Data lifecycle: https://lua-api.factorio.com/latest/auxiliary/data-lifecycle.html
- Wiki Modding: https://wiki.factorio.com/Modding
- Tutorial (Gangsir): https://wiki.factorio.com/Tutorial:Modding_tutorial/Gangsir
- factorio-data GitHub: https://github.com/wube/factorio-data
- Mod Portal: https://mods.factorio.com
- Форумы (моддинг/спрайты): https://forums.factorio.com

Патчноуты (2.0.x):
- 2.0.0 сводка: https://wiki.factorio.com/Version_history/2.0.0
- 2.0.7 (Fulgora/Aquilo/quality): https://forums.factorio.com/viewtopic.php?t=116184
- 2.0.46: https://forums.factorio.com/viewtopic.php?t= (Reddit: https://www.reddit.com/r/factorio/comments/1kajza7/version_2046/)
- 2.0.76: https://forums.factorio.com/viewtopic.php?t=132893 (Reddit: https://www.reddit.com/r/factorio/comments/1recz1s/version_2076/)
- Space Age обзор: https://www.holy.gg/en/post/factorio-2-0-space-age-release-date-planets-major-changes

Графика / 3D (Blender):
- Как делали спрайты (Reddit/форумы): https://www.reddit.com/r/factorio/comments/sht3il/how_were_the_factorio_sprites_made/
- Blender setup + shadow catcher: https://forums.factorio.com/viewtopic.php?t=114275
- Spritify addon: https://github.com/jmattspartacus/blender_spritify
- Гайд спрайт-листов в Blender: https://forums.factorio.com/viewtopic.php?t= (поиск "Making spritesheets with Blender")
- FFF арт (Albert): https://factorio.com/blog/author/Albert

Инструменты:
- FMTK (VSCode): https://github.com/justarandomgeek/vscode-factoriomod-debug (ныне FMTK)
- luacheck: https://github.com/lunarmodules/luacheck
- Lua Language Server: https://github.com/LuaLS/lua-language-server

---
*Документ сгенерирован как исследовательская база для моддинга Factorio 2.0–2.0.76.
Обновляй при выходе новых патчей и сверяй поля прототипов с lua-api.factorio.com (ветка latest).*
