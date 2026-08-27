-- Рецепт: 50 рыб -> 1 рыбная печка.
-- Категория "crafting" => крафтится и игроком вручную, и в сборщике.
-- enabled = false => изначально закрыт, открывается технологией.
local recipe = {
  type = "recipe",
  name = "fish-furnace",
  enabled = false,
  energy_required = 4,
  category = "crafting",
  ingredients = {
    { type = "item", name = "fish", amount = 50 }
  },
  results = {
    { type = "item", name = "fish-furnace", amount = 1 }
  }
}

data:extend{ recipe }
