-- prototypes/example-technology.lua
-- Технология, открывающая рецепт example-item.
-- Положи файл graphics/tech/example-technology.png (256x256, icon_mipmaps = 4).

local tech = {
  type = "technology",
  name = "example-technology",
  icon = "__mod-template__/graphics/tech/example-technology.png",
  icon_size = 256,
  icon_mipmaps = 1,  -- плейсхолдер-иконка одноуровневая; для финальных иконок используй 4 и mipmapped PNG
  effects = {
    { type = "unlock-recipe", recipe = "example-item" }
  },
  prerequisites = {},
  unit = {
    count = 50,
    ingredients = {
      { type = "item", name = "automation-science-pack", amount = 1 }
    },
    time = 30
  },
  order = "z-a",
}

data:extend{ tech }
