-- prototypes/example-recipe.lua
-- Рецепт: 1 железная плита -> 1 example-item.

local recipe = {
  type = "recipe",
  name = "example-item",
  enabled = true,            -- доступен сразу (без технологии). Поставь false + unlock через technology.
  energy_required = 1,
  ingredients = {
    { type = "item", name = "iron-plate", amount = 1 }
  },
  results = {
    { type = "item", name = "example-item", amount = 1 }
  },
}

data:extend{ recipe }
