-- control.lua — RUNTIME СТАДИЯ (выполняется во время игры).
-- Реагируем на события. Каждый мод имеет свой Lua-инстанс и свою глобальную таблицу `global`.
-- ВСЕ переменные здесь должны быть `local` (иначе мод сломается в мультиплеере).

local function on_built(e)
  -- e.created_entity для ручной постройки, e.entity для постройки роботом
  local ent = e.created_entity or e.entity
  if ent and ent.valid and ent.name == "example-machine" then
    -- TODO: твоя логика при постройке машины
    -- log("Example machine built at " .. serpent.line(ent.position))
  end
end

-- Вызывается один раз при первом появлении мода в сохранении
script.on_init(function()
  global.example_mod = global.example_mod or {}
end)

-- Вызывается при каждой загрузке сохранения (восстанавливает global)
script.on_load(function()
  -- обычно здесь пересоздавать метатаблицы/кэши, если нужно
end)

-- Вызывается при изменении конфигурации (версия игры/мода, добавление модов, настройки)
script.on_configuration_changed(function()
  -- миграция состояния при апдейте мода
end)

script.on_event(defines.events.on_built_entity, on_built)
script.on_event(defines.events.on_robot_built_entity, on_built)
