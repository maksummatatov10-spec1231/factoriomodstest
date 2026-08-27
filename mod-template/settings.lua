-- settings.lua — СТАДИЯ НАСТРОЕК.
-- Определяет настройки мода, видимые игроку ДО старта игры.
-- scope:
--   "startup"          — влияет на прототипы, читается в data stage (через глобальную `settings`)
--   "runtime-global"   — меняется в игре, видят все
--   "runtime-per-user" — меняется в игре, персонально для игрока
--
-- ВАЖНО: текстовые файлы мода ДОЛЖНЫ быть в UTF-8 (с 2.0.25 ANSI больше не грузится).

data:extend({
  {
    type = "bool-setting",
    name = "mod-template-enable-example",
    default_value = true,
    order = "a",
    scope = "startup"
  }
})
