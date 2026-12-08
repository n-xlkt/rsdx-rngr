"""What each color is for: the usage guide.

Every port reads this table, so one element takes the same color in every port.
A row names a role, or an accent tier and a family, as in "normal green". The
roles and the tiers are in docs/contract.md.

The Neovim port is the reference. The `neovim` field names the highlight groups
that set the row there. A row without one is a proposal, for a port that shows
an element Neovim does not have.
"""

from typing import NamedTuple


class Use(NamedTuple):
    """One element, the color it takes, and its source in the Neovim port."""

    slot: str
    element: str
    color: str
    neovim: tuple[str, ...] = ()


USAGE: dict[str, tuple[Use, ...]] = {
    "Surfaces": (
        Use("surface.editor", "Editor and page", "bg", ("Normal",)),
        Use(
            "surface.panel",
            "Side panels, inactive splits, and menus",
            "subtle_bg",
            ("NormalNC", "StatusLineNC", "Pmenu"),
        ),
        Use("surface.popup", "Floating windows", "gutter", ("NormalFloat",)),
        Use("surface.current_line", "Current line", "subtle_bg", ("CursorLine",)),
        Use("surface.selection", "Selected text", "deep green", ("Visual",)),
        Use("surface.search", "Search matches", "deep yellow", ("Search",)),
        Use(
            "surface.current_search",
            "Current search match",
            "bright orange",
            ("CurSearch",),
        ),
        Use("surface.highlight", "Highlighted text, such as ==mark==", "deep yellow"),
        Use("surface.separator", "Window separators", "gutter", ("WinSeparator",)),
        Use("surface.border", "Popup borders", "normal cyan", ("FloatBorder",)),
    ),
    "Text": (
        Use("text.normal", "Body text", "fg", ("Normal",)),
        Use("text.panel", "Text in a panel", "dim_fg", ("NormalNC", "Pmenu")),
        Use("text.muted", "Comments and secondary text", "comment", ("Comment",)),
        Use(
            "text.faint",
            "Line numbers and hidden characters",
            "conceal",
            ("LineNr", "NonText"),
        ),
        Use(
            "text.current_line_number",
            "Current line number",
            "bright green",
            ("CursorLineNr",),
        ),
        Use("text.punctuation", "Punctuation", "muted_fg", ("Delimiter",)),
        Use("text.title", "Titles", "normal cyan", ("Title",)),
        Use("text.directory", "Directories", "normal blue", ("Directory",)),
        Use(
            "text.matching_bracket",
            "Matching bracket",
            "normal orange",
            ("MatchParen",),
        ),
    ),
    "Syntax": (
        Use("syntax.keyword", "Keywords", "normal green", ("Statement", "@keyword")),
        Use("syntax.string", "Strings", "normal red", ("String",)),
        Use("syntax.character", "Characters", "bright blue", ("Character",)),
        Use(
            "syntax.constant",
            "Numbers, booleans, and constants",
            "normal orange",
            ("Constant",),
        ),
        Use(
            "syntax.identifier",
            "Variables, parameters, and properties",
            "bright pink",
            ("Identifier",),
        ),
        Use("syntax.member", "Fields", "bright cyan", ("@variable.member",)),
        Use("syntax.function", "Functions", "normal cyan", ("Function",)),
        Use("syntax.type", "Types", "normal magenta", ("Type",)),
        Use("syntax.operator", "Operators", "normal blue", ("Operator",)),
        Use(
            "syntax.special",
            "Built-ins, escapes, and preprocessor",
            "normal pink",
            ("Special", "PreProc"),
        ),
        Use("syntax.tag", "Markup tags", "bright green", ("Tag",)),
    ),
    "Markup": (
        Use(
            "markup.heading_1",
            "Heading 1",
            "normal red",
            ("@markup.heading.1.markdown",),
        ),
        Use(
            "markup.heading_2",
            "Heading 2",
            "normal orange",
            ("@markup.heading.2.markdown",),
        ),
        Use(
            "markup.heading_3",
            "Heading 3",
            "normal yellow",
            ("@markup.heading.3.markdown",),
        ),
        Use(
            "markup.heading_4",
            "Heading 4",
            "normal green",
            ("@markup.heading.4.markdown",),
        ),
        Use(
            "markup.heading_5",
            "Heading 5",
            "normal cyan",
            ("@markup.heading.5.markdown",),
        ),
        Use(
            "markup.heading_6",
            "Heading 6",
            "normal blue",
            ("@markup.heading.6.markdown",),
        ),
        Use("markup.link", "Link text", "bright cyan", ("@markup.link",)),
        Use("markup.url", "URLs", "bright blue", ("@markup.link.url",)),
        Use(
            "markup.code", "Inline code and code blocks", "normal red", ("@markup.raw",)
        ),
        Use("markup.list", "List markers", "normal cyan", ("@markup.list",)),
        Use(
            "markup.task_done",
            "Checked task",
            "normal green",
            ("@markup.list.checked",),
        ),
        Use(
            "markup.task_open", "Open task", "normal blue", ("@markup.list.unchecked",)
        ),
        Use("markup.tag", "Tags, such as #tag", "bright green"),
        Use("markup.quote", "Quote border", "deep cyan"),
    ),
    "Status": (
        Use("status.error", "Errors", "bright red", ("DiagnosticError",)),
        Use("status.warning", "Warnings", "bright yellow", ("DiagnosticWarn",)),
        Use("status.info", "Information", "bright blue", ("DiagnosticInfo",)),
        Use("status.hint", "Hints", "bright cyan", ("DiagnosticHint",)),
        Use("status.ok", "Success", "bright green", ("DiagnosticOk",)),
        Use("status.todo", "To-do markers", "bright pink", ("Todo",)),
        Use("status.added", "Added lines", "normal green", ("Added",)),
        Use("status.changed", "Changed lines", "normal blue", ("Changed",)),
        Use("status.removed", "Removed lines", "normal red", ("Removed",)),
    ),
    "Controls": (
        Use("control.accent", "Buttons, checkboxes, and toggles", "normal green"),
    ),
}
