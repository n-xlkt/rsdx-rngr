"""What each color is for: the usage guide.

Every port reads this guide, so one element takes the same color in every port.
A row names an element by its function, not by the name one application gives
it. Its color is a role, or an accent tier and a family, as in "normal green".
The roles and the tiers are in docs/contract.md.

The colors follow the Neovim port, the most complete port. Each port maps its
own elements to these rows. The Neovim mapping is in rsdx-rngr.nvim.
"""

from typing import NamedTuple


class Use(NamedTuple):
    """One element and the color it takes."""

    slot: str
    element: str
    color: str


USAGE: dict[str, dict[str, tuple[Use, ...]]] = {
    "General": {
        "Backgrounds": (
            Use("background.pane", "Background pane", "bg"),
            Use(
                "background.secondary",
                "Secondary panes: sidebars, inactive splits, status bars, menus",
                "subtle_bg",
            ),
            Use(
                "background.raised",
                "Raised surfaces: popups, floating windows",
                "gutter",
            ),
            Use(
                "background.selected_item",
                "The selected or current item in a list or a menu,"
                " such as the current page in a navigation",
                "gutter",
            ),
            Use("background.current_line", "Current line", "subtle_bg"),
            Use("background.selection", "Selected text", "deep green"),
            Use("background.search", "Search matches", "deep yellow"),
            Use("background.current_search", "Current search match", "bright orange"),
            Use("background.highlight", "Highlighted text", "deep orange"),
        ),
        "Borders": (
            Use("border.separator", "Separators between panes", "gutter"),
            Use("border.popup", "Popup borders", "normal cyan"),
            Use("border.hover", "Borders under the pointer", "conceal"),
            Use("border.focus", "Focused borders", "bright green"),
        ),
        "Typography": (
            Use(
                "text.pane_title",
                "The title of a pane or a floating window",
                "bright_fg",
            ),
            Use("text.body", "Body copy", "fg"),
            Use("text.secondary", "Text in a secondary pane", "dim_fg"),
            Use(
                "text.nav_minor",
                "Secondary navigation, such as the outline of a page",
                "muted_fg",
            ),
            Use("text.title", "Title (source view)", "normal cyan"),
            Use("text.subtle", "Subtle text", "comment"),
            Use("text.faint", "Faint text: line numbers, hidden characters", "conceal"),
            Use("text.on_accent", "Text on an accent background", "bg"),
            Use(
                "text.on_bright",
                "Text on a bright background, such as the current search match",
                "gutter",
            ),
            Use("text.link", "Links", "bright blue"),
            Use(
                "text.link_visited",
                "Visited links, and the link to the current page",
                "bright magenta",
            ),
            Use("text.link_hover", "Links under the pointer", "normal blue"),
            Use("text.url", "URLs", "bright blue"),
            Use("text.tag", "Tags and pills", "bright blue"),
            Use("text.directory", "Directories and folders", "normal blue"),
        ),
        "Status": (
            Use("status.success", "Success", "bright green"),
            Use("status.warning", "Warnings", "bright yellow"),
            Use("status.error", "Errors", "bright red"),
            Use("status.info", "Information", "bright blue"),
            Use("status.hint", "Hints", "bright cyan"),
            Use("status.todo", "To-do markers", "bright pink"),
        ),
        "Controls": (
            Use("control.accent", "Buttons and toggles", "normal green"),
            Use("control.accent_hover", "Controls under the pointer", "soft green"),
            Use("control.cursor", "Cursor", "fg"),
            Use("control.cursor_text", "Text under the cursor", "bg"),
        ),
    },
    "Code": {
        "Syntax": (
            Use("syntax.keyword", "Keywords", "normal green"),
            Use("syntax.string", "Strings", "normal red"),
            Use("syntax.character", "Characters", "bright blue"),
            Use("syntax.constant", "Constants, numbers, booleans", "normal orange"),
            Use(
                "syntax.special",
                "Escape sequences, built-ins, preprocessor",
                "normal pink",
            ),
            Use("syntax.comment", "Comments", "comment"),
            Use("syntax.operator", "Operators", "normal blue"),
            Use("syntax.punctuation", "Braces and delimiters", "muted_fg"),
            Use("syntax.function", "Functions and methods", "normal cyan"),
            Use("syntax.variable", "Variables, parameters, properties", "bright pink"),
            Use("syntax.member", "Fields and members", "bright cyan"),
            Use("syntax.type", "Types and classes", "normal magenta"),
            Use("syntax.tag", "Markup tags", "bright green"),
        ),
        "Editor": (
            Use("editor.line_number", "Line numbers", "conceal"),
            Use("editor.current_line_number", "Current line number", "bright green"),
            Use("editor.matching_bracket", "Matching bracket", "normal orange"),
            Use("editor.fold", "Folded lines", "bright cyan"),
        ),
    },
    "Writing": {
        "Headings": (
            Use("heading.1", "Heading 1 (source view)", "normal red"),
            Use("heading.2", "Heading 2 (source view)", "normal orange"),
            Use("heading.3", "Heading 3 (source view)", "normal yellow"),
            Use("heading.4", "Heading 4 (source view)", "normal green"),
            Use("heading.5", "Heading 5 (source view)", "normal cyan"),
            Use("heading.6", "Heading 6 (source view)", "normal blue"),
        ),
        "Markup": (
            Use("markup.code", "Inline code and code blocks", "normal red"),
            Use("markup.list", "List markers", "normal cyan"),
            Use("markup.task_done", "Checked task", "normal green"),
            Use("markup.task_open", "Open task", "normal blue"),
            Use("markup.quote", "Quote borders", "normal cyan"),
        ),
        # Rule 9 of docs/usage.md: render-markdown.nvim sorts each callout
        # type, and each sort takes the row of the same meaning.
        "Callouts": (
            Use(
                "callout.info",
                "Info callouts: note, abstract, summary, info, todo",
                "bright blue",
            ),
            Use(
                "callout.success",
                "Success callouts: tip, hint, success, check, done",
                "bright green",
            ),
            Use("callout.hint", "Hint callouts: important, example", "bright cyan"),
            Use(
                "callout.warning",
                "Warning callouts: warning, attention, question, help",
                "bright yellow",
            ),
            Use(
                "callout.error",
                "Error callouts: caution, failure, missing, danger, error, bug",
                "bright red",
            ),
            Use(
                "callout.quote",
                "Quote callouts, and callouts of a type with no sort",
                "normal cyan",
            ),
        ),
    },
    "Version control": {
        "Diff": (
            Use("diff.added", "Added lines", "normal green"),
            Use("diff.changed", "Changed lines", "normal blue"),
            Use("diff.removed", "Removed lines", "normal red"),
            Use("diff.added_background", "Added text background", "bright green"),
            Use("diff.changed_background", "Changed text background", "bright blue"),
            Use("diff.removed_background", "Removed text background", "bright red"),
            Use("diff.changed_words", "Changed words background", "bright cyan"),
            Use("diff.text", "Text on a diff background", "gutter"),
        ),
    },
}


def rows() -> list[Use]:
    """Return every row, in guide order."""
    return [
        use
        for groups in USAGE.values()
        for section in groups.values()
        for use in section
    ]
