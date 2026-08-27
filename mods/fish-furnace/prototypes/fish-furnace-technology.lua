-- Технология «Рыбная печка»: обычная технология за красную науку.
local tech = {
  type = "technology",
  name = "fish-furnace",
  icon = "__fish-furnace__/graphics/tech/fish-furnace.png",
  icon_size = 256,
  icon_mipmaps = 1,
  effects = {
    { type = "unlock-recipe", recipe = "fish-furnace" }
  },
  prerequisites = {},
  unit = {
    count = 10,
    ingredients = {
      { type = "item", name = "automation-science-pack", amount = 1 }
    },
    time = 10
  },
  order = "a-a[fish-furnace]"
}

data:extend{ tech }
