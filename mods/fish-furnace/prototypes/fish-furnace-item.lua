-- Предмет «Рыбная печка» (то, что кладётся в инвентарь и ставится).
local item = {
  type = "item",
  name = "fish-furnace",
  icons = {
    { icon = "__fish-furnace__/graphics/icons/fish-furnace.png", icon_size = 64, icon_mipmaps = 1 },
    { icon = "__fish-furnace__/graphics/icons/hr-fish-furnace.png", icon_size = 128, icon_mipmaps = 1, scale = 0.5 }
  },
  subgroup = "smelting-machine",
  order = "a[fish-furnace]",
  place_result = "fish-furnace",
  stack_size = 50
}

data:extend{ item }
