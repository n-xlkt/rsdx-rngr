-- lua/rsdx_rngr/palette.lua
-- 108-color macro palette: 9 families x 12 shades
-- generated from the rsdx-rngr oklch color system
-- 0-indexed to match Python shade numbering (0000-1100)

local M = {}

M.gray = {
  [0] = '#f6fcf5', -- bonemeal
  [1] = '#e0e7df', -- zeolite
  [2] = '#d3d9d2', -- ash
  [3] = '#c6cdc5', -- moonstone
  [4] = '#adb3ac', -- fossil
  [5] = '#888e87', -- pewter
  [6] = '#656b64', -- granite
  [7] = '#444943', -- hornblende
  [8] = '#30342f', -- shale
  [9] = '#262a25', -- graphite
  [10] = '#1c211b', -- obsidian
  [11] = '#0b0f0a', -- bone smoke
}

M.red = {
  [0] = '#fceef0', -- rose blush
  [1] = '#f9dce0', -- rose pearl
  [2] = '#f0cdd2', -- rose quartz
  [3] = '#e8bec4', -- rose clay
  [4] = '#d2a3aa', -- rose horizon
  [5] = '#ad7d85', -- rose haze
  [6] = '#875a62', -- rose dusk
  [7] = '#623b42', -- rose eggplant
  [8] = '#48282e', -- rose flare
  [9] = '#3a2025', -- rose thorn
  [10] = '#2c191c', -- rose gloom
  [11] = '#1d1315', -- rose licorice
}

M.orange = {
  [0] = '#fbefe8', -- shifting veil
  [1] = '#f7dfd2', -- faded grain
  [2] = '#eed1c0', -- spice whisper
  [3] = '#e5c3ae', -- wan mirage
  [4] = '#cfa891', -- pilgrimage shroud
  [5] = '#aa826b', -- bazaar miasma
  [6] = '#855f49', -- sunset embers
  [7] = '#603f2b', -- antumbric bloom
  [8] = '#462c1b', -- penumbric bloom
  [9] = '#392316', -- umbric bloom
  [10] = '#2b1b11', -- shaded dune
  [11] = '#1c140f', -- eclipse dune
}

M.yellow = {
  [0] = '#f5f2e6', -- vapor vulture
  [1] = '#ebe5cd', -- static gecko
  [2] = '#dfd8bb', -- pulse pangolin
  [3] = '#d4cba8', -- surge scorpion
  [4] = '#bbb289', -- jetstream jackal
  [5] = '#978c62', -- crash caracal
  [6] = '#736940', -- acid axolotl
  [7] = '#514822', -- hazard hyena
  [8] = '#3a3314', -- rumble hornet
  [9] = '#2f2910', -- matrix mantis
  [10] = '#241f0d', -- ghost moth
  [11] = '#18160e', -- blackbox beetle
}

M.green = {
  [0] = '#ecf5ea', -- phantom mist
  [1] = '#daead6', -- plasma growth
  [2] = '#cadec6', -- holo spore
  [3] = '#bbd3b5', -- venom rhizome
  [4] = '#9fba99', -- silent terra
  [5] = '#799673', -- ranger
  [6] = '#577251', -- reseda
  [7] = '#374f32', -- lichen virus
  [8] = '#253921', -- shell rot
  [9] = '#1e2e1b', -- swamp lair
  [10] = '#172314', -- cypher mire
  [11] = '#121811', -- abyssal rift
}

M.cyan = {
  [0] = '#e7f6f3', -- flashbang
  [1] = '#ceece7', -- photic ops
  [2] = '#bbe1da', -- pale verdigris
  [3] = '#a8d5ce', -- arctic camo
  [4] = '#89bdb5', -- battleship
  [5] = '#619890', -- field fatigue
  [6] = '#3d746d', -- feldgrau
  [7] = '#1e524b', -- gunmetal
  [8] = '#0f3b36', -- murk camo
  [9] = '#0d2f2b', -- trench depths
  [10] = '#0b2421', -- aphotic ops
  [11] = '#0e1817', -- false flag
}

M.blue = {
  [0] = '#e7f4fa', -- white space
  [1] = '#d0e9f6', -- lunar lander
  [2] = '#bddded', -- antimatter
  [3] = '#abd1e3', -- uranian
  [4] = '#8cb9cd', -- orbit
  [5] = '#6594a9', -- cadet
  [6] = '#427084', -- space
  [7] = '#234e5f', -- outer space
  [8] = '#143846', -- deep space
  [9] = '#112d38', -- dead space
  [10] = '#0d222b', -- null moon
  [11] = '#0e181c', -- hushed nebula
}

M.magenta = {
  [0] = '#eff1fd', -- ether violet
  [1] = '#e0e3fa', -- snow violet
  [2] = '#d2d5f2', -- twilight violet
  [3] = '#c4c8ea', -- cloud violet
  [4] = '#a9aed5', -- amethyst violet
  [5] = '#8489b1', -- hyper violet
  [6] = '#62658b', -- ultra violet
  [7] = '#424466', -- shadow violet
  [8] = '#2e304b', -- cinder violet
  [9] = '#25273c', -- night violet
  [10] = '#1c1e2e', -- garnet violet
  [11] = '#14151d', -- void violet
}

M.pink = {
  [0] = '#f7eef8', -- ether blush
  [1] = '#f0def1', -- snow pearl
  [2] = '#e5cfe7', -- twilight quartz
  [3] = '#dbc0dd', -- cloud clay
  [4] = '#c3a5c6', -- amethyst horizon
  [5] = '#9f80a1', -- hyper haze
  [6] = '#7a5d7d', -- ultra dusk
  [7] = '#573d59', -- shadow eggplant
  [8] = '#3f2a41', -- cinder flare
  [9] = '#332234', -- night thorn
  [10] = '#271a28', -- garnet gloom
  [11] = '#1a141a', -- void licorice
}

return M
