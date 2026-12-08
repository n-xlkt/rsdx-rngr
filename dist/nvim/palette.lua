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
  [0] = '#f9eff2', -- rose blush
  [1] = '#fadbe5', -- rose pearl
  [2] = '#eecdd8', -- rose quartz
  [3] = '#e3bfcb', -- rose clay
  [4] = '#cba5b2', -- rose horizon
  [5] = '#ab7d8d', -- rose haze
  [6] = '#855a6a', -- rose dusk
  [7] = '#5d3d48', -- rose eggplant
  [8] = '#452933', -- rose flare
  [9] = '#392029', -- rose thorn
  [10] = '#2d1820', -- rose gloom
  [11] = '#1b1416', -- rose licorice
}

M.orange = {
  [0] = '#f9efeb', -- shifting veil
  [1] = '#faded2', -- faded grain
  [2] = '#efd0c3', -- spice whisper
  [3] = '#e4c2b4', -- wan mirage
  [4] = '#cca899', -- pilgrimage shroud
  [5] = '#ac816f', -- bazaar miasma
  [6] = '#875e4c', -- sunset embers
  [7] = '#5e3f32', -- antumbric bloom
  [8] = '#462b20', -- penumbric bloom
  [9] = '#392218', -- umbric bloom
  [10] = '#2e1911', -- shaded dune
  [11] = '#1b1412', -- eclipse dune
}

M.yellow = {
  [0] = '#f5f2e9', -- vapor vulture
  [1] = '#ede4ca', -- static gecko
  [2] = '#e1d7ba', -- pulse pangolin
  [3] = '#d5caab', -- surge scorpion
  [4] = '#bcb18f', -- jetstream jackal
  [5] = '#998b62', -- crash caracal
  [6] = '#756840', -- acid axolotl
  [7] = '#514729', -- hazard hyena
  [8] = '#3b3217', -- rumble hornet
  [9] = '#302810', -- matrix mantis
  [10] = '#251f09', -- ghost moth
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
  [0] = '#e9f5f3', -- flashbang
  [1] = '#cbede9', -- photic ops
  [2] = '#bbe1dc', -- pale verdigris
  [3] = '#abd4d0', -- arctic camo
  [4] = '#8fbbb7', -- battleship
  [5] = '#609893', -- field fatigue
  [6] = '#3c746f', -- feldgrau
  [7] = '#26504c', -- gunmetal
  [8] = '#133a37', -- murk camo
  [9] = '#0c2f2c', -- trench depths
  [10] = '#062522', -- aphotic ops
  [11] = '#101817', -- false flag
}

M.blue = {
  [0] = '#ebf3f9', -- white space
  [1] = '#cfe9fa', -- lunar lander
  [2] = '#bfdcef', -- antimatter
  [3] = '#b0d0e4', -- uranian
  [4] = '#95b6cc', -- orbit
  [5] = '#6892ac', -- cadet
  [6] = '#466f87', -- space
  [7] = '#2d4c5e', -- outer space
  [8] = '#1b3646', -- deep space
  [9] = '#142c3a', -- dead space
  [10] = '#0c222e', -- null moon
  [11] = '#11171b', -- hushed nebula
}

M.magenta = {
  [0] = '#f0f1fa', -- ether violet
  [1] = '#e1e2fd', -- snow violet
  [2] = '#d4d5f2', -- twilight violet
  [3] = '#c6c7e7', -- cloud violet
  [4] = '#adaecf', -- amethyst violet
  [5] = '#8788b0', -- hyper violet
  [6] = '#64648b', -- ultra violet
  [7] = '#444461', -- shadow violet
  [8] = '#303049', -- cinder violet
  [9] = '#26263c', -- night violet
  [10] = '#1d1d30', -- garnet violet
  [11] = '#15151b', -- void violet
}

M.pink = {
  [0] = '#f7eff5', -- ether blush
  [1] = '#f4dcef', -- snow pearl
  [2] = '#e8cee3', -- twilight quartz
  [3] = '#ddc1d7', -- cloud clay
  [4] = '#c4a6bf', -- amethyst horizon
  [5] = '#a27f9d', -- hyper haze
  [6] = '#7e5c78', -- ultra dusk
  [7] = '#573e53', -- shadow eggplant
  [8] = '#402a3d', -- cinder flare
  [9] = '#352132', -- night thorn
  [10] = '#291927', -- garnet gloom
  [11] = '#191418', -- void licorice
}

return M
