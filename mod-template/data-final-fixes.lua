-- data-final-fixes.lua — СТАДИЯ ПРОТОТИПОВ (раунд 3, последний шанс).
-- Все моды уже определили свои прототипы. Здесь удобно менять базу / другие моды.
--
-- Пример: сделать железный сундук крепче.
-- data.raw["container"]["iron-chest"].max_health = 1000

-- Пример: включить Quality для своего предмета (требует мода quality / Space Age):
-- if mods["quality"] then
--   data.raw["item"]["example-item"].quality = "common"
-- end
