# Contributing

Rules for a change to this repository. They apply to every contributor, human
or automated.

A hook, a CI job, or a test enforces each rule. A rule that no tool can check
does not belong here.

## Setup

```bash
uv sync
brew install lefthook cocogitto taplo actionlint editorconfig-checker markdownlint-cli2
lefthook install
```

## Change lifecycle

```mermaid
flowchart LR
    B["branch<br/>type/slug"] --> C["commit<br/>cog + check-subject"]
    C --> P["pull request<br/>title + body checks"]
    P --> S["squash merge"]
    S --> L["cog bump<br/>tag + CHANGELOG"]
```

## Branch names

Pattern: `<type>/<slug>`

- `<type>` is one of the commit types below.
- `<slug>` is lower case, with hyphens between words.
- `<slug>` holds 48 characters at most.
- Never commit to `main`.

| Example | Result |
| --- | --- |
| `feat/json-palette-export` | accept |
| `json-export` | reject: no type |
| `fix/Stale_Dist` | reject: upper case and underscore |
| `feat/a-slug-that-runs-past-the-forty-eight-character-limit` | reject: too long |

[`check-branch.sh`](.github/scripts/check-branch.sh) holds the rule. The
pre-push hook and the `branch-name` CI job both call it.

## Commit messages

Pattern: `<type>(<scope>): <subject>`

Two checks run. Neither covers the whole rule.

| Check | Covers |
| --- | --- |
| `cog verify` | structure, breaking-change markers, history |
| [`check-subject.sh`](.github/scripts/check-subject.sh) | types, scopes, case, full stop, 72-character limit |

`cog verify` accepts `Fix: Capitalized And Wrong.` The script is therefore not
optional. The same script checks the pull request title, so one file holds the
rules.

| Type | Use for | In changelog |
| --- | --- | --- |
| `feat` | a new capability | yes |
| `fix` | corrected behavior | yes |
| `perf` | faster, same behavior | yes |
| `refactor` | same behavior, different structure | yes |
| `docs` | documentation only | yes |
| `test` | tests only | no |
| `build` | packaging, dependencies, toolchain | no |
| `ci` | workflows and hooks | no |
| `chore` | anything else | no |
| `revert` | reverts a commit | yes |

Scopes: `rules`, `core`, `formats`, `templates`, `cli`, `dist`, `docs`, `tests`,
`deps`, `ci`.

Subject rules:

- Write in the imperative.
- Start in lower case.
- Add no full stop at the end.

A breaking change needs `!` before the colon, and a `BREAKING CHANGE:` footer
that names the break. A change to a stable item in
[docs/contract.md](docs/contract.md) is breaking.

```text
fix(rules)!: calculate the variant table from tier and polarity

BREAKING CHANGE: the bright accent index moves in all six variants. Every
generated file changes.
```

## Pull requests

- The title follows the commit pattern. The squash merge uses it.
- [The template](.github/pull_request_template.md) sets the required sections.
- The `pr-body` job rejects an empty section and an unchecked box.
- Merge by squash only. One pull request gives one changelog entry.

## Changelog

`CHANGELOG.md` follows Keep a Changelog. `cocogitto` writes it. Never edit it by
hand.

```bash
cog changelog --at <tag>            # preview
LEFTHOOK=0 cog bump --auto          # tag, bump, write, push
```

Two rules apply to the release command:

- `LEFTHOOK=0` is required. The `changelog-is-generated` hook rejects a staged
  `CHANGELOG.md`, which is the file cog must write. `cog.toml` runs the format,
  lint, type, boundary, test, and output checks in `pre_bump_hooks`, so the gate
  still runs.
- `CHANGELOG.md` must keep its `- - -` separator. cog inserts each release after
  that line and stops with an error when the line is absent.

Run the bump before branch protection blocks a direct push to `main`.

## Checks

```bash
uv run ruff format --check . && uv run ruff check .
uv run ty check
uv run lint-imports
uv run deptry .
uv run pip-audit --skip-editable
uv run pytest
markdownlint-cli2
editorconfig-checker
```

`--skip-editable` skips this package only. This package installs as editable and
is not on PyPI. The check still covers every dependency.

A warning is a failure. CI treats it that way.

## Toolchain

Each tool covers one thing.

| Tool | Covers |
| --- | --- |
| `ruff` | lint and format |
| `ty` | types |
| `import-linter` | architecture boundaries |
| `deptry` | unused, missing, and misplaced dependencies |
| `pip-audit` | dependency vulnerabilities |
| `cocogitto` | commit format, changelog, version bump |
| `markdownlint-cli2` | Markdown |
| `taplo` | TOML |
| `actionlint` | GitHub Actions workflows |
| `editorconfig-checker` | whitespace and line endings |
| `lefthook` | runs the above on commit and push |

Dropped, because another tool covers the same ground:

| Dropped | Covered by |
| --- | --- |
| `bandit` | ruff `S` |
| `isort`, `black` | ruff |
| `mypy`, `basedpyright` | `ty` |
| `radon`, `xenon` | ruff `C901`, `PLR` |
| `vulture` | ruff `F401`, `ARG`, `ERA` |
| `commitlint`, `git-cliff` | `cocogitto` |

`ty` is 0.0.x, so its configuration stays small. Mark a Protocol
`@runtime_checkable`, and assert that each adapter satisfies it. That test
covers a gap in a beta checker.

## Suppressions

Every suppression carries a reason.

| Suppression | Reason |
| --- | --- |
| ruff `COM812`, `ISC001` | The formatter owns them. |
| ruff `D203`, `D213` | Each contradicts another rule. Pick one. |
| ruff `CPY001` | A copyright header on each file breaks the comment policy. |
| ruff `T201` in `cli.py` | A driver reports on stdout. |
| ruff `S101`, `PLR2004`, `D103`, `INP001` in tests | Standard for a test tree. |
| `# noqa: S701` in `formats/_environment.py` | The rule targets HTML. No adapter emits HTML, and escaping corrupts the formats that do exist. One environment holds the suppression for every adapter. |
| `indent_size = unset` for Markdown | An ordered-list continuation takes 3 spaces. |
| ruff `N802` in `formats/base.py` | The port declares `NAME` and `EXTENSION` as read-only properties, so a module satisfies it. |

Add no suppression without a reason in this table.

## Comments

Code says what. A comment says why.

Delete on sight:

- A header comment that repeats the path.
- A comment that repeats the next line.
- A banner such as `# ==========`.
- Commented-out code. Ruff `ERA` rejects it.

Keep:

- A docstring on each public module, class, and function.
- A comment that records a constraint the code cannot show.

Ruff `TD` and `FIX` reject a bare `TODO`. Give it an owner and a link.

## Tests

The domain is pure. A domain test therefore needs zero mocks. A mock in
`tests/core/` marks a design defect.

| Directory | Purpose | Rule |
| --- | --- | --- |
| `tests/core/` | rules and derivation | Pure. Zero mocks. |
| `tests/golden/` | rendered output | One approval file for each format. |
| `tests/adapters/` | the writer and the driver | An in-memory writer only. |

Five rules keep the suite small:

1. Assert no single hex value. One golden file holds all 108.
2. Parameterize across the 6 variants and the 9 families. A copied test body
   with a changed input is a defect.
3. Assert a property, not an example. Use `hypothesis` only when the input space
   exceeds a hand-written list. Six variants suit `parametrize`.
4. Test no language feature and no library. A frozen dataclass and `coloraide`
   both work.
5. Gate coverage on `core/` and `rules.py`. Golden files cover the adapters.

List the tests and their category first. Consolidate. Then write the code.

## Generated output

`dist/` holds the output of each format. Git tracks it. CI fails when it differs
from the rules. `rsdx-rngr.nvim` copies its two data files from `dist/nvim/`.

```bash
uv run rsdx-rngr --format alacritty
```

The palette tables in `README.md` and the tables in `docs/usage.md` come from the
`chips` format. A script copies each one between its two markers. CI fails when
a document differs.

```bash
uv run rsdx-rngr --format chips
uv run python .github/scripts/sync-docs.py
```

## Documents

| Document | Question |
| --- | --- |
| `README.md` | What is it, and how do I use it? |
| `ARCHITECTURE.md` | How is the code organized? |
| `CONTRIBUTING.md` | What rules must I follow to change it? |
| `CHANGELOG.md` | What changed? |
| `docs/design-principles.md` | Why do the colors look as they do? |
| `docs/usage.md` | Which color does each element use? |
| `docs/contract.md` | What can I depend on? |

Rules:

- Each document answers one question.
- One document holds each fact. Link from the others.
- `docs/contract.md` wins any disagreement about the color system.
- The four root files keep their conventional names.
- `AGENTS.md` and `CLAUDE.md` are symlinks to this file, not copies.
- A non-standard name belongs under `docs/`.

## Language

All prose uses ASD-STE100 Simplified Technical English, Issue 9. The standard
holds 53 rules and a dictionary of about 900 approved words.

| Rule | Limit |
| --- | --- |
| Sentence length, procedure | 20 words |
| Sentence length, description | 25 words |
| Sentences in a paragraph | 6 |
| Voice | active for a procedure |
| Verb forms | infinitive, imperative, and the simple tenses only |
| Compound tense | none. Write `received`, never `have received`. |
| `-ing` form | an approved Technical Name only |
| Words in a noun cluster | 3. Not checked: the rule needs a part-of-speech tagger. |
| Ideas per sentence | one |

Write a directive, not a record. State what the repository is, never what it
was. `CHANGELOG.md` holds the history.

Prefer, in this order: bullets, tables, trees, Mermaid diagrams, prose.

`.github/scripts/check-language.py` enforces every mechanical rule above. The
dictionary needs a license, so the script holds a deny-list instead of the full
word list. The [asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill)
gives authoring guidance to an agent. It runs no check, so it does not replace
the script.
