-- Сущность «Рыбная печка»: копия каменной печки (burner, любое топливо),
-- но crafting_speed в 4 раза больше. Графика заменена на рыбью.
local ff = table.deepcopy(data.raw["furnace"]["stone-furnace"])

ff.name = "fish-furnace"
ff.icons = {
  { icon = "__fish-furnace__/graphics/icons/fish-furnace.png", icon_size = 64, icon_mipmaps = 1 },
  { icon = "__fish-furnace__/graphics/icons/hr-fish-furnace.png", icon_size = 128, icon_mipmaps = 1, scale = 0.5 }
}
-- убираем унаследованные от каменной печки поля icon/icon_size, чтобы не конфликтовали с icons
ff.icon = nil
ff.icon_size = nil
ff.icon_mipmaps = nil
ff.minable = { mining_time = 0.2, result = "fish-furnace" }
ff.max_health = 200
ff.crafting_speed = 4                         -- в 4 раза быстрее каменной печки
ff.energy_usage = "90kW"
ff.crafting_categories = { "smelting" }
ff.source_inventory_size = 1
ff.result_inventory_size = 1

-- Графика: тело (кадр 1) + анимированный огонь (12 кадров, draw_as_glow).
ff.animation = {
  layers = {
    {
      filename = "__fish-furnace__/graphics/entity/fish-furnace/fish-furnace.png",
      priority = "extra-high",
      width = 72, height = 96, frame_count = 1, shift = util.by_pixel(0, 0),
      hr_version = {
        filename = "__fish-furnace__/graphics/entity/fish-furnace/hr-fish-furnace.png",
        priority = "extra-high",
        width = 144, height = 192, frame_count = 1, scale = 0.5
      }
    },
    {
      filename = "__fish-furnace__/graphics/entity/fish-furnace/fish-furnace-fire.png",
      priority = "extra-high",
      width = 24, height = 28, frame_count = 12, line_length = 12,
      shift = util.by_pixel(0, 18), draw_as_glow = true,
      hr_version = {
        filename = "__fish-furnace__/graphics/entity/fish-furnace/hr-fish-furnace-fire.png",
        priority = "extra-high",
        width = 48, height = 56, frame_count = 12, line_length = 12,
        shift = util.by_pixel(0, 18), draw_as_glow = true, scale = 0.5
      }
    }
  }
}

data:extend{ ff }
