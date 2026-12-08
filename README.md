# rsdx-rngr

A color system for terminals, editors, and applications. This repository is the
factory: it holds the rules and generates every theme file.

Each port lives in its own repository. This one generates the data they consume.

## Install

```bash
uv sync
```

## Use

Generate every variant for one format:

```bash
uv run rsdx-rngr --format alacritty
```

Write the output somewhere else:

```bash
uv run rsdx-rngr --format alacritty --output /tmp/themes
```

The command works from any directory.

## Formats

| Format | Status |
| --- | --- |
| Alacritty | available |
| Ghostty | available |
| JSON palette export | available |
| Macchina | available |
| Neovim | data files available; the colorscheme is [rsdx-rngr.nvim](https://github.com/n-xlkt/rsdx-rngr.nvim) |
| Obsidian, on the Minimal theme | available: one snippet with all six variants and `--rsdx-*` tokens |
| Obsidian Publish, on Minimal Publish | available: `sknt` for dark, `sxbx` for light |
| Slack | available |
| Zathura | available |
| kitty, wezterm, Xresources | planned |

A port reads `dist/json/palette.json`. The file holds the 108 swatches, and
each variant with its terminal colors, its roles, and its accents.

The comment at the top of each Ghostty, Macchina, Obsidian, Publish, Slack, and
Zathura file tells you where to put it.

## Variants

Six variants, named `sknt`, `sxbx`, `rpls`, `zrdn`, `xybr`, and `kxxn`. Each one
is a contrast tier crossed with a polarity. `rpls` is the default.

[docs/contract.md](docs/contract.md) defines them. It has priority.

## Documents

Each document answers one question.

| Document | Question |
| --- | --- |
| [docs/design-principles.md](docs/design-principles.md) | Why do the colors look like this? |
| [docs/contract.md](docs/contract.md) | What can I depend on? |
| [ARCHITECTURE.md](ARCHITECTURE.md) | How is the code organized? |
| [CONTRIBUTING.md](CONTRIBUTING.md) | What rules must I follow to change it? |
| [CHANGELOG.md](CHANGELOG.md) | What changed? |

## License

MIT.
