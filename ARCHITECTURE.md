# Architecture

Ports and adapters. The domain holds the rules. Adapters translate the domain
into a target format. The driver connects them.

## Dependency direction

```mermaid
flowchart LR
    CLI["cli.py<br/>driver"] --> FMT["formats/<br/>adapters"]
    FMT --> CORE["core/ + rules.py<br/>domain"]
    CORE -.->|forbidden| FMT
    CORE -.->|forbidden| CLI
    linkStyle 2,3 stroke:#c00,stroke-dasharray:4
```

`uv run lint-imports` fails the build on a reverse import.

## Laws

- The domain imports nothing that performs I/O.
- The domain imports no adapter and no driver.
- An adapter holds no rules. It converts a model into text.
- Only the driver connects an adapter to the domain.
- Nothing imports the driver.

Banned in the domain: `jinja2`, `pathlib`, `os`, `io`, `importlib`, `argparse`.

## The coloraide exception

The domain imports `coloraide`. This obeys the laws.

- `coloraide` imports only `math`, `cmath`, `decimal`, `bisect`, `functools`,
  `itertools`, `operator`, `re`, `typing`, and `warnings`.
- It performs no I/O. It opens no file.
- It is a value library, in the same class as `decimal`.
- A ban on all third-party imports forces a hand-written color space. That
  result is worse.

Do not wrap `coloraide` in a port. A port with one implementation and no I/O
adds a layer and gives nothing.

## Structure

```text
src/rsdx_rngr/
├── rules.py          the rules, and the variant table they build
├── names.py          the name of each swatch
├── usage.py          the usage guide: the color of each element
├── core/
│   └── generation.py the palette, the reductions, the roles, the system
├── formats/
│   ├── base.py       the port every adapter satisfies
│   ├── _environment.py  the shared Jinja environment
│   └── <format>.py   one output adapter for each format
├── templates/        loaded with importlib.resources, never by path
└── cli.py            the driver
tests/
└── core/             pure. zero mocks.
```

## Pipeline

```mermaid
flowchart LR
    R["rules.py"] --> M["macro palette<br/>9 x 12"]
    N["names.py"] --> M
    R --> V["variant table<br/>6 configs"]
    M --> P["variant palette<br/>16 ANSI + pair"]
    M --> O["roles<br/>10 per variant"]
    V --> P
    V --> O
    M --> S["system"]
    P --> S
    O --> S
    S --> A["adapter"]
    T["template"] --> A
    A --> F["dist/"]
```

## The variant table

`rules.py` builds the table from two inputs. It stores no index.

| Constant | Meaning | Values |
| --- | --- | --- |
| `TIER_INSET` | inset from both ends of the ramp | 0, 2, 3 |
| `TIER_NORMAL_DEPTH` | steps from the background to the normal accent | 7, 4, 3 |
| `ACCENT_GAP` | further steps to the bright accent | 1 |
| `TIER_FAMILY` | the family that holds the primary pair | gray, gray, green |
| `VARIANT_CODENAMES` | maps a tier and a polarity to a codename | 6 entries |

Two properties follow from the structure:

- The dark member takes the far end. The light member mirrors it. A light
  variant cannot disagree with its dark partner.
- The polarity gives the sign of the accent step. The bright accent always holds
  more contrast than the normal accent.

[docs/contract.md](docs/contract.md) lists the invariants.

## Data shapes

| Shape | Fields |
| --- | --- |
| `VariantConfig` | `contrast`, `polarity`, `bg_family`, `bg_idx`, `fg_family`, `fg_idx`, `normal_idx`, `bright_idx` |
| `Swatch` | `shade`, `hex`, `name`, `oklch` |
| `MacroPalette` | `family -> list[Swatch]` |
| `VariantPalette` | 16 ANSI colors, and the primary pair |
| `RoleSwatch` | `family`, `shade`, `hex`, `name` |
| `Variant` | `config`, `terminal`, `roles`, `accents` |
| `System` | `schema_version`, `families`, `palette`, `variants`, `default`, `aliases` |

Every adapter receives the `System`. A template for one variant reads
`palette`, `variant`, and `system`.

A template reads each element color from a row of the usage guide,
`docs/usage.md`. The `token` filter gives a row as a CSS token, and the `use`
filter gives it as a hex value. A template does not read a role or an accent for
an element. The 16 ANSI colors come from `palette`, the terminal palette.

`VariantConfig` is a `TypedDict`. An index therefore types as an integer.

## Output rules

| Output | Method | Reason |
| --- | --- | --- |
| JSON | `json.dumps(sort_keys=True)` | A template gives an escape hazard. Jinja2 autoescape suits HTML only. |
| Lua | a Jinja2 template | The output must equal the file in `rsdx-rngr.nvim`, byte for byte. |
| Flat key-value text | a Jinja2 template | A person reads and compares these files. A template controls the header and the alignment. |

A template holds no logic. The template is then data, and the adapter is a pure
function.

## Add an output format

Nothing in `core/` changes.

1. Add `src/rsdx_rngr/templates/<format>.<ext>.j2` for a flat format. Read
   each element color from a row of the usage guide.
2. Add `src/rsdx_rngr/formats/<format>.py`. Give it `NAME`, `UNMAPPED`, and
   `render(system)`. The function returns each file name with its content.
   `UNMAPPED` lists the rows, or the sections, that the format has no element
   for.
3. Add the module to `FORMATTERS` in `cli.py`, and to `DRAWING` in
   `tests/core/test_port_coverage.py`. That test fails until the format maps
   or lists each row.
4. Add a golden test.
