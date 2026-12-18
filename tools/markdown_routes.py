"""Bounded Markdown syntax shared by the maintainer and installed-note checks. No file I/O."""

from html import unescape
import re


def field_value(key, raw):
    """Read the simple single-line fields used by decisions and shared guides."""
    value = raw.strip()
    if key != "tags":
        quoted = re.fullmatch(r"""(?:"([^"]*)"|'([^']*)')(?:\s+#.*)?""", value)
        if quoted:
            # Whitespace inside quotes belongs to the field, including dates and status.
            content = quoted[1] or quoted[2] or ""
            return content if content.strip() else ""
    plain = re.split(r"(?:^|\s)#", value, maxsplit=1)[0].strip()
    return "" if plain.lower() in {"null", "~"} else plain


def without_blocks(name, body):
    """Exclude fenced examples and HTML comment blocks before scanning inline markup."""
    lines = []
    fence = None
    block_comment = False
    # Consume the optional separator after each '>' before measuring fence indentation.
    # A possessive match keeps nested quotes unambiguous (Python 3.11+).
    quote = r"(?: {0,3}> ?+)"
    # Keep the full list marker width, including any indentation before the marker.
    item = r"( {0,3}(?:[-+*]|\d{1,9}[.)]) {1,4})"
    for line in body.splitlines():
        # A line-leading HTML comment hides the rest of its closing line as well.
        if block_comment or (not fence and re.match(r" {0,3}<!--", line)):
            block_comment = "-->" not in line
            lines.append("")
            continue
        if fence:
            if re.fullmatch(fence, line):
                fence = None
            continue
        marker = re.match(r"(" + quote + r"*)(?:" + item + r"| {0,3})(`{3,}|~{3,})", line)
        if marker:
            # A quoted example must close at its own depth, never inside another fence.
            depth = marker[1].count(">")
            indent = len(marker[2] or "")
            fence = rf"{quote}{{{depth}}} {{{indent},{indent + 3}}}" + marker[3] + r"+[ \t]*"
        else:
            lines.append(line)
    if fence:
        raise AssertionError(f"{name}: unterminated code fence")
    return "\n".join(lines)


inline_comment = r"<!--.*?(?:-->|\Z)"


def visible_prose(text):
    # Tabs are blank for content checks but cannot supply a literal space in a heading or marker.
    return re.sub(inline_comment, "\t", text, flags=re.S)


def page_body(path, text):
    text = re.sub(r"\A---[ \t]*\n.*?^---[ \t]*(?:\n|\Z)", "", text, count=1, flags=re.M | re.S)
    return without_blocks(path, text.expandtabs(4))


def navigation_text(path, text, *, headings=False):
    # Shipped notes reserve four-space indentation for code. Keep code-formatted
    # link labels visible, but never follow a link demonstrated inside a code span.
    # After the separator of a quote or list item, four more spaces also start code.
    container = r"(?:>|(?:[-+*]|\d{1,9}[.)])(?= ))"
    indented = rf"^(?: {{4}}| {{0,3}}(?:{container} {{0,4}})*{container} {{5}})[^\n]*"
    span = r"(?<!`)(`+)(?!`)(?:(?!\n[ \t]*\n).)*?(?<!`)\1(?!`)"

    html_example = r"(?i:<(?P<tag>pre|code|script|style|textarea)(?:[ \t][^>]*)?>.*?(?:</(?P=tag)[ \t]*>|\Z))"

    def visible(match):
        if match[1] is None:
            return "\t" if match[0].startswith("<") else ""
        width = len(match[1])
        content = match[0][width:-width]
        if headings:
            # Keep rendered words for slugs, without making code into a heading or link.
            return "·" + re.sub(r"[^\w -]", "·", content.replace("\n", " ")) + "·"
        return "CODE" if content.strip() else " "

    # Read in order. A comment can end on an indented line, and a code example
    # can contain a literal comment opener.
    return re.sub("|".join((indented, span, inline_comment, html_example)), visible,
                  page_body(path, text), flags=re.M | re.S)


# Match the standalone authoring check. The stage also checks headings and non-note files.
inline_link = re.compile(
    r'(\\*)(!?)\[((?:[^\[\]\\]|\\.|\[[^\[\]]*\])*)\]\([ \t]*'
    r'(<[^<>]+>|(?:[^<>()\s\\]|\\.|\([^()]*\))+)'
    r"""(?:[ \t]+(?:"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\((?:[^()\\]|\\.)*\)))?[ \t]*\)"""
)


def links(path, text):
    """Read single-line links with plain or angle-bracketed paths and optional titles."""
    for line in text.splitlines():
        if "](" not in line:
            continue
        # A literal escaped closing bracket cannot end a link label.
        if re.search(r"(?<!\\)(?:\\\\)*\]\(", inline_link.sub("", line)):
            raise AssertionError(f"{path}: unsupported inline link, check syntax and URL encoding")
        for escapes, image, label, target in inline_link.findall(line):
            if len(escapes) % 2:
                if not image:
                    continue  # An escaped opening bracket is literal text.
                image = ""  # An escaped exclamation mark leaves an ordinary link.
            yield target.strip("<>"), "" if image or not unescape(label).strip() else label.strip()


def heading_offsets(text):
    """Map each supplied ATX fragment to the end of its heading, including duplicate titles."""
    offsets = {}
    for heading in re.finditer(r"^ {0,3}#{1,6}[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$", text, re.M):
        title = inline_link.sub(r"\3", heading[1])
        base = re.sub(r"[^\w -]", "", title.strip().lower()).replace(" ", "-")
        anchor = base
        suffix = 0
        while anchor in offsets:
            suffix += 1
            anchor = f"{base}-{suffix}"
        offsets[anchor] = heading.end()
    return offsets


def fragments(path, source):
    """Use rendered words, including inline code, for both consumers' heading targets."""
    return heading_offsets(navigation_text(path, source, headings=True))
