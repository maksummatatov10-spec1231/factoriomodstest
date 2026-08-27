-- prototypes/example-machine.lua
-- ПРИМЕР сущности (assembly-машина) — НЕ подключён в data.lua по умолчанию.
-- Раскомментируй require в data.lua ТОЛЬКО после того, как положишь графику:
--   graphics/entity/example-machine/example-machine.png  (и hr-версию)
--   graphics/entity/example-machine/example-machine-shadow.png

local machine = {
  type = "assembling-machine",
  name = "example-machine",
  icon = "__mod-template__/graphics/icons/example-machine.png",
  icon_size = 64,
  icon_mipmaps = 4,
  flags = { "placeable-neutral", "player-creation" },
  minable = { mining_time = 0.2, result = "example-machine" },
  max_health = 300,
  corpse = "assembling-machine-1-remnants",
  dying_explosion = "assembling-machine-1-explosion",
  collision_box = { { -1.2, -1.2 }, { 1.2, 1.2 } },
  selection_box = { { -1.5, -1.5 }, { 1.5, 1.5 } },
  fluid_boxes = {},
  energy_usage = "90kW",
  crafting_speed = 1,
  ingredient_count = 4,
  energy_source = {
    type = "electric",
    usage_priority = "secondary-input"
  },
  crafting_categories = { "crafting" },
  allowed_effects = { "consumption", "speed", "productivity", "pollution" },
  animation = {
    layers = {
      {
        filename = "__mod-template__/graphics/entity/example-machine/example-machine.png",
        priority = "high",
        width = 108,
        height = 119,
        frame_count = 1,
        shift = util.by_pixel(0, -0.5),
        hr_version = {
          filename = "__mod-template__/graphics/entity/example-machine/hr-example-machine.png",
          priority = "high",
          width = 214,
          height = 237,
          frame_count = 1,
          shift = util.by_pixel(0, -0.5),
          scale = 0.5
        }
      },
      {
        filename = "__mod-template__/graphics/entity/example-machine/example-machine-shadow.png",
        priority = "high",
        width = 132,
        height = 82,
        frame_count = 1,
        draw_as_shadow = true,
        shift = util.by_pixel(24, 6),
        hr_version = {
          filename = "__mod-template__/graphics/entity/example-machine/hr-example-machine-shadow.png",
          priority = "high",
          width = 264,
          height = 164,
          frame_count = 1,
          draw_as_shadow = true,
          shift = util.by_pixel(24, 6),
          scale = 0.5
        }
      }
    }
  },
  working_visualisations = {
    {
      effect = "none",
      animation = {
        filename = "__mod-template__/graphics/entity/example-machine/example-machine-working.png",
        priority = "high",
        width = 108,
        height = 119,
        frame_count = 1,
        shift = util.by_pixel(0, -0.5),
        scale = 0.5
      }
    }
  },
}

data:extend{ machine }
