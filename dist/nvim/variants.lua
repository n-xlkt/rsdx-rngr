---Variant configurations, generated from the factory rules.
---
---Do not edit by hand. The factory derives every index from a contrast tier and
---a polarity, so a light variant is always the exact mirror of its dark partner,
---and the bright accent always holds more contrast than the normal accent.
---
---Source: rsdx-rngr/src/rsdx_rngr/rules.py

---@class RsdxVariantConfig
---@field contrast 'high'|'mid'|'low'
---@field polarity 'dark'|'light'
---@field bg_family string
---@field bg_idx integer
---@field fg_family string
---@field fg_idx integer
---@field normal_idx integer
---@field bright_idx integer

local M = {}

---@type table<string, RsdxVariantConfig>
M.configs = {
  dggr = { contrast = 'high', polarity = 'dark', bg_family = 'gray', bg_idx = 11, fg_family = 'gray', fg_idx = 0, normal_idx = 5, bright_idx = 4 },
  sxbx = { contrast = 'high', polarity = 'light', bg_family = 'gray', bg_idx = 0, fg_family = 'gray', fg_idx = 11, normal_idx = 6, bright_idx = 7 },
  rpls = { contrast = 'mid', polarity = 'dark', bg_family = 'gray', bg_idx = 9, fg_family = 'gray', fg_idx = 2, normal_idx = 5, bright_idx = 4 },
  zrdn = { contrast = 'mid', polarity = 'light', bg_family = 'gray', bg_idx = 2, fg_family = 'gray', fg_idx = 9, normal_idx = 6, bright_idx = 7 },
  crsl = { contrast = 'low', polarity = 'dark', bg_family = 'green', bg_idx = 8, fg_family = 'green', fg_idx = 3, normal_idx = 5, bright_idx = 4 },
  kxxn = { contrast = 'low', polarity = 'light', bg_family = 'green', bg_idx = 3, fg_family = 'green', fg_idx = 8, normal_idx = 6, bright_idx = 7 },
}

M.default = 'rpls'

---@type table<string, string>
M.aliases = {
  ['rsdx-rngr-dark'] = 'rpls',
  ['rsdx-rngr-light'] = 'zrdn',
}

M.SHADES_PER_FAMILY = 12
M.LAST_SHADE = M.SHADES_PER_FAMILY - 1

return M
