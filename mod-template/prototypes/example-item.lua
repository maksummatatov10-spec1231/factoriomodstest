-- prototypes/example-item.lua
-- Простой новый предмет. icon_size ОБЯЗАТЕЛЬНО указывать (для предметов 2.0 стандарт = 64).
-- Положи файл graphics/icons/example-item.png (64x64, icon_mipmaps = 4).

local item = {
  type = "item",
  name = "example-item",
  icon = "__mod-template__/graphics/icons/example-item.png",
  icon_size = 64,
  icon_mipmaps = 1,  -- плейсхолдер-иконка одноуровневая; для финальных иконок используй 4 и mipmapped PNG
  subgroup = "intermediate-product",
  order = "z[example]",
  stack_size = 200,
}

data:extend{ item }
