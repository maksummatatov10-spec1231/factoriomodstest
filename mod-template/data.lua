-- data.lua — СТАДИЯ ПРОТОТИПОВ (раунд 1).
-- Здесь определяем СВОИ новые прототипы. Файлы из prototypes/ подключаем через require.
-- Править чужие прототипы нужно в data-updates.lua / data-final-fixes.lua (см. ниже),
-- иначе можно поймать nil, если нужный мод загрузится позже.

require("prototypes.example-item")
require("prototypes.example-recipe")
require("prototypes.example-technology")

-- Раскомментируй, когда будешь добавлять сущность И кладёшь её графику в graphics/entity/:
-- require("prototypes.example-machine")
