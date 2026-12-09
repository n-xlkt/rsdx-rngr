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
  [0] = '#faeff0', -- rose blush
  [1] = '#fbdbe0', -- rose pearl
  [2] = '#f0cdd2', -- rose quartz
  [3] = '#e5bfc5', -- rose clay
  [4] = '#cda5ab', -- rose horizon
  [5] = '#ad7d85', -- rose haze
  [6] = '#875a62', -- rose dusk
  [7] = '#5e3d43', -- rose eggplant
  [8] = '#46292e', -- rose flare
  [9] = '#3a2025', -- rose thorn
  [10] = '#2e181c', -- rose gloom
  [11] = '#1b1415', -- rose licorice
}

M.orange = {
  [0] = '#f9f0eb', -- shifting veil
  [1] = '#f9dfcf', -- faded grain
  [2] = '#eed1c0', -- spice whisper
  [3] = '#e3c3b1', -- wan mirage
  [4] = '#cba996', -- pilgrimage shroud
  [5] = '#aa826b', -- bazaar miasma
  [6] = '#855f49', -- sunset embers
  [7] = '#5d402f', -- antumbric bloom
  [8] = '#452c1d', -- penumbric bloom
  [9] = '#392316', -- umbric bloom
  [10] = '#2d1a0f', -- shaded dune
  [11] = '#1b1511', -- eclipse dune
}

M.yellow = {
  [0] = '#f4f2e9', -- vapor vulture
  [1] = '#ebe5ca', -- static gecko
  [2] = '#dfd8bb', -- pulse pangolin
  [3] = '#d3cbab', -- surge scorpion
  [4] = '#bab28f', -- jetstream jackal
  [5] = '#978c62', -- crash caracal
  [6] = '#736940', -- acid axolotl
  [7] = '#4f4829', -- hazard hyena
  [8] = '#393317', -- rumble hornet
  [9] = '#2f2910', -- matrix mantis
  [10] = '#241f0a', -- ghost moth
  [11] = '#181610', -- blackbox beetle
}

M.green = {
  [0] = '#eef4ec', -- phantom mist
  [1] = '#d8ebd4', -- plasma growth
  [2] = '#cadec6', -- holo spore
  [3] = '#bcd2b7', -- venom rhizome
  [4] = '#a1b99c', -- silent terra
  [5] = '#799673', -- ranger
  [6] = '#577251', -- reseda
  [7] = '#3a4e35', -- lichen virus
  [8] = '#273823', -- shell rot
  [9] = '#1e2e1b', -- swamp lair
  [10] = '#162313', -- cypher mire
  [11] = '#131712', -- abyssal rift
}

M.cyan = {
  [0] = '#eaf5f3', -- flashbang
  [1] = '#cbede7', -- photic ops
  [2] = '#bbe1da', -- pale verdigris
  [3] = '#acd4ce', -- arctic camo
  [4] = '#8fbcb4', -- battleship
  [5] = '#619890', -- field fatigue
  [6] = '#3d746d', -- feldgrau
  [7] = '#26504b', -- gunmetal
  [8] = '#143a35', -- murk camo
  [9] = '#0d2f2b', -- trench depths
  [10] = '#072521', -- aphotic ops
  [11] = '#101817', -- false flag
}

M.blue = {
  [0] = '#eaf4f8', -- white space
  [1] = '#cdeaf8', -- lunar lander
  [2] = '#bddded', -- antimatter
  [3] = '#aed1e1', -- uranian
  [4] = '#92b8c9', -- orbit
  [5] = '#6594a9', -- cadet
  [6] = '#427084', -- space
  [7] = '#2a4d5c', -- outer space
  [8] = '#183744', -- deep space
  [9] = '#112d38', -- dead space
  [10] = '#0a232d', -- null moon
  [11] = '#10171a', -- hushed nebula
}

M.magenta = {
  [0] = '#f0f1fa', -- ether violet
  [1] = '#dfe3fd', -- snow violet
  [2] = '#d2d5f2', -- twilight violet
  [3] = '#c4c8e8', -- cloud violet
  [4] = '#aaaed0', -- amethyst violet
  [5] = '#8489b1', -- hyper violet
  [6] = '#62658b', -- ultra violet
  [7] = '#424561', -- shadow violet
  [8] = '#2e3049', -- cinder violet
  [9] = '#25273c', -- night violet
  [10] = '#1c1d30', -- garnet violet
  [11] = '#15161c', -- void violet
}

M.pink = {
  [0] = '#f6eff6', -- ether blush
  [1] = '#f1ddf2', -- snow pearl
  [2] = '#e5cfe7', -- twilight quartz
  [3] = '#d9c1db', -- cloud clay
  [4] = '#c1a7c3', -- amethyst horizon
  [5] = '#9f80a1', -- hyper haze
  [6] = '#7a5d7d', -- ultra dusk
  [7] = '#553f56', -- shadow eggplant
  [8] = '#3e2b40', -- cinder flare
  [9] = '#332234', -- night thorn
  [10] = '#281929', -- garnet gloom
  [11] = '#191419', -- void licorice
}

return M
