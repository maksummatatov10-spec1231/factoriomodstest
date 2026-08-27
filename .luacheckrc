-- .luacheckrc — конфиг luacheck для модов Factorio.
-- Factorio предоставляет ряд глобальных переменных; говорим luacheck их не ругать.

globals = {
  "data",      -- таблица прототипов (data stage)
  "mods",      -- словарь активных модов и версий
  "settings",  -- стартовые настройки (data stage)
  "log",       -- факториевский log()
  "serpent",   -- сериализатор, доступен в control stage
  "util",      -- библиотека util (by_pixel и т.п.)
}

read_globals = {
  "game", "script", "defines",
  "table", "string", "math",
  "pairs", "ipairs", "next", "select",
  "type", "tostring", "tonumber",
  "pcall", "xpcall", "error", "assert",
  "rawget", "rawset", "setmetatable", "getmetatable",
  "unpack", "require", "print"
}

-- Не считать неиспользуемые локальные ошибкой (в модах часто есть заготовки)
unused = false

-- Не проверяем сгенерированные/внешние файлы
exclude_files = {
  ".vscode/",
  "**/vendor/**"
}
