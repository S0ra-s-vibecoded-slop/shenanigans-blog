#!/usr/bin/env python3
"""Render the built site into ANSI truecolour text under public/ansi/.

Reads every public/*.html (the Zola output), extracts <main>, and writes a
plain text copy styled like the website in the terminal: purple headings and
links, muted meta text, bar-marked blockquotes and code blocks. No
dependencies, no interactivity; meant to be `cat`-ed or served as-is once
nginx puts a user-agent redirect in front of it.

Run it after `zola build` (build.sh does both):

    python3 scripts/ansi.py [public-dir]
"""

import html.parser
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.normpath(
    sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, os.pardir, "public")
)

RESET = "\x1b[0m"

# The dark scheme of the site, lifted for a terminal background.
FG = "38;2;208;208;208"  # --fg #d0d0d0
INK = "38;2;242;242;242"  # --ink #f2f2f2
MUTED = "38;2;156;156;156"  # --muted #9c9c9c
LINK = "38;2;194;91;168"  # --link #c25ba8
BAR = "38;2;151;0;128"  # --accent #770066, lifted a touch so a bar reads

BAR_CHAR = "┃ "

# Prose wraps here, like code does: 80 columns, word boundaries where possible.
WRAP = 80
SGR = re.compile(r"\x1b\[[0-9;]*m")


def visible_len(text):
    return len(SGR.sub("", text))


def wrap_ansi(line, width=WRAP):
    """Wrap one rendered line at `width` visible columns, ignoring escapes."""
    if visible_len(line) <= width:
        return [line]
    out = []
    chars = []
    vcnt = []  # visible columns before each char; escapes carry their column
    col = 0
    for piece in re.split(r"(\x1b\[[0-9;]*m)", line):
        if not piece:
            continue
        if piece[0] == "\x1b":
            chars.append(piece)
            vcnt.append(col)
            continue
        for ch in piece:
            chars.append(ch)
            vcnt.append(col)
            col += 1
            if col >= width:
                # Break at the last space of this line; hard-break if there is none.
                cut = -1
                for i in range(len(chars) - 1, -1, -1):
                    if chars[i] == " ":
                        cut = i
                        break
                if cut >= 0:
                    out.append("".join(chars[:cut]))
                    chars, vcnt = chars[cut + 1:], vcnt[cut + 1:]
                    col = visible_len("".join(chars))
                else:
                    out.append("".join(chars))
                    chars, vcnt, col = [], [], 0
    out.append("".join(chars))
    return out


def wrap_block(text, width=WRAP):
    out = []
    for line in text.split("\n"):
        out.extend(wrap_ansi(line, width))
    return "\n".join(out)


class Style:
    __slots__ = ("bold", "italic", "underline", "strike", "fg")

    def __init__(self, bold=False, italic=False, underline=False, strike=False, fg=None):
        self.bold = bold
        self.italic = italic
        self.underline = underline
        self.strike = strike
        self.fg = fg

    def overlay(self, **kw):
        return Style(
            bold=kw.get("bold", self.bold),
            italic=kw.get("italic", self.italic),
            underline=kw.get("underline", self.underline),
            strike=kw.get("strike", self.strike),
            fg=kw.get("fg", self.fg),
        )

    def codes(self):
        c = []
        if self.bold:
            c.append("1")
        if self.italic:
            c.append("3")
        if self.underline:
            c.append("4")
        if self.strike:
            c.append("9")
        if self.fg:
            c.append(self.fg)
        return c

    def render(self, text):
        c = self.codes()
        if not c or not text:
            return text
        return "\x1b[%sm%s%s" % (";".join(c), text, RESET)


class Node:
    def __init__(self, tag, attrs):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []

    @property
    def cls(self):
        return self.attrs.get("class", "")


def has_cls(node, cls):
    return bool(node.cls) and cls in node.cls.split()


VOID = {"br", "hr", "img", "input", "meta", "link"}
SKIP = {"img", "svg", "input", "button", "script", "style", "form", "noscript"}
INLINE_TAGS = {"a", "code", "em", "i", "strong", "b", "span", "small", "time", "del", "br"}
HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}


class Builder(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", [])
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs)
        self.stack[-1].children.append(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, attrs))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def parse(text):
    b = Builder()
    b.feed(text)
    return b.root


def style_for(node, st):
    t = node.tag
    if t in ("em", "i"):
        return st.overlay(italic=True)
    if t in ("strong", "b"):
        return st.overlay(bold=True)
    if t == "del":
        return st.overlay(strike=True)
    if t == "code":
        return st.overlay(fg=MUTED)
    if t in ("small", "time"):
        return st.overlay(fg=MUTED)
    if t == "a":
        if has_cls(node, "zola-anchor"):
            return st.overlay(fg=MUTED)
        return st.overlay(underline=True, fg=LINK)
    return st


def collapse(text):
    return re.sub(r"\s+", " ", text).strip()


# The site origin, learned from each page's canonical link, so internal links
# can carry a little hint of their path: (posts/the-shadowbanned-account).
ORIGIN = None


def origin_of(html_text):
    m = re.search(r'rel="canonical"\s+href="([^"]+)"', html_text)
    if not m:
        return None
    mm = re.match(r"(https?://[^/]+)", m.group(1))
    return mm.group(1) if mm else None


def link_hint(node):
    href = node.attrs.get("href", "")
    if ORIGIN and href.startswith(ORIGIN):
        path = href[len(ORIGIN):].strip("/")
        return path or None
    return None


def render_link(node, st, hints=True):
    text = render_inline(node, style_for(node, st))
    if hints:
        path = link_hint(node)
        if path:
            text += " " + Style(fg=MUTED).render("(%s)" % path)
    return text


def render_inline(node, st, pre=False, hints=True):
    out = []
    for ch in node.children:
        if isinstance(ch, str):
            if pre:
                out.append(st.render(ch))
            else:
                # Soft wraps in the HTML source are spaces, not line breaks.
                out.append(st.render(re.sub(r"\s*\n\s*", " ", ch)))
        elif ch.tag in SKIP:
            continue
        elif ch.tag == "br":
            out.append("\n")
        elif ch.tag == "a":
            out.append(render_link(ch, st, hints))
        elif ch.tag in INLINE_TAGS:
            out.append(render_inline(ch, style_for(ch, st), pre, hints))
        else:
            # A block inside an inline slot (div.row and friends): flatten it.
            out.append(render_inline(ch, st, pre, hints))
    return "".join(out)


def bar(text, fg=BAR):
    out = []
    for line in text.split("\n"):
        line = line.rstrip()
        if line:
            out.append("\x1b[%sm%s\x1b[0m%s" % (BAR, BAR_CHAR, line))
        else:
            out.append("\x1b[%sm%s" % (BAR, BAR_CHAR.rstrip()))
    return "\n".join(out)


def heading_style(level, st):
    s = st.overlay(bold=True, fg=LINK if level <= 2 else INK)
    return s


def render_li(node, st, ctx):
    bullet, pad = ctx["bullet"], ctx["pad"]
    bullet_w = WRAP - visible_len(bullet)
    lines = []
    hint = None
    for ch in node.children:
        if isinstance(ch, str) or ch.tag in SKIP:
            continue
        if ch.tag == "div":
            # An entry row: title link, then the date. The hint rides on its
            # own line below the row, so it lands at the bottom whether the
            # row wraps or not.
            part = render_inline(ch, st, hints=False)
            for sub in ch.children:
                if not isinstance(sub, str) and sub.tag == "a":
                    path = link_hint(sub)
                    if path:
                        hint = Style(fg=MUTED).render("(%s)" % path)
                    break
        elif ch.tag in INLINE_TAGS:
            part = render_inline(ch, st)
        else:
            part = render_blocks(ch, st, ctx)
        part = re.sub(r" {2,}", " ", part).strip()
        if not part:
            continue
        wrapped = wrap_block(part, bullet_w)
        if not lines:
            lines.append(bullet + wrapped)
        else:
            lines.append(wrapped)
    if hint:
        lines.insert(1, hint)
    if not lines:
        return bullet + render_inline(node, st)
    if len(lines) == 1:
        return lines[0]
    # Continuation lines start under the first character of the link.
    indent = " " * visible_len(bullet)
    return lines[0] + "\n" + "\n".join(indent + l for l in lines[1:])


def render_blocks(node, st, ctx):
    blocks = []
    for ch in node.children:
        if isinstance(ch, str):
            continue
        t = ch.tag
        if t in SKIP:
            continue
        if t in HEADINGS:
            level = int(t[1])
            text = collapse(render_inline(ch, st))
            if not text:
                continue
            if has_cls(ch, "eyebrow"):
                blocks.append(st.overlay(fg=MUTED).render(text))
                continue
            # The hash of the site's heading anchor lives in CSS, so say it here.
            anchor = any(
                not isinstance(c, str) and c.tag == "a" and has_cls(c, "zola-anchor")
                for c in ch.children
            )
            body = heading_style(level, st).render(text)
            if anchor:
                body = "\x1b[%sm#\x1b[0m %s" % (MUTED, body)
            blocks.append(body)
        elif t == "p":
            s = st
            if has_cls(ch, "lede") or has_cls(ch, "eyebrow") or has_cls(ch, "muted") or has_cls(ch, "search-status"):
                s = st.overlay(fg=MUTED)
            text = collapse(render_inline(ch, s))
            if text:
                blocks.append(wrap_block(text))
        elif t == "pre":
            text = render_inline(ch, st, pre=True)
            if text.strip():
                blocks.append(bar(wrap_block(text.strip("\n"), WRAP - 2)))
        elif t == "blockquote":
            inner = []
            for c in ch.children:
                if isinstance(c, str):
                    if c.strip():
                        inner.append(c.strip())
                elif c.tag in SKIP:
                    continue
                elif c.tag == "p":
                    inner.append(wrap_block(collapse(render_inline(c, st.overlay(fg=MUTED))), WRAP - 2))
                else:
                    inner.append(wrap_block(collapse(render_inline(c, st)), WRAP - 2))
            text = "\n\n".join(p for p in inner if p)
            if text:
                blocks.append(bar(text))
        elif t in ("ul", "ol"):
            items = []
            n = 0
            for li in ch.children:
                if isinstance(li, str) or li.tag != "li":
                    continue
                n += 1
                if ch.tag == "ol":
                    bullet = "\x1b[%sm%d. %s" % (MUTED, n, RESET)
                else:
                    bullet = "\x1b[%sm• %s" % (LINK, RESET)
                items.append(render_li(li, st, {"bullet": bullet, "pad": 0}))
            if items:
                blocks.append("\n".join(items))
        elif t == "hr":
            blocks.append("\x1b[%sm%s\x1b[0m" % (MUTED, "──────"))
        else:
            inner = render_blocks(ch, st, ctx)
            if not inner:
                # An inline-only container (div.row, div.tags): flatten it.
                inner = collapse(render_inline(ch, st))
            if inner:
                blocks.append(inner)
    return "\n\n".join(blocks)


def render_page(path):
    global ORIGIN
    with open(path, encoding="utf-8") as f:
        html = f.read()
    ORIGIN = origin_of(html)
    m = re.search(r"<main[^>]*>(.*)</main>", html, re.S)
    if not m:
        return ""
    root = parse("<root>" + m.group(1) + "</root>")
    text = render_blocks(root, Style(), {"bullet": "", "pad": 0})
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text + "\n"


def out_path(rel):
    if rel.endswith(os.sep + "index.html") or rel.endswith("index.html"):
        return rel[: -len("index.html")] + "index.txt"
    return rel[: -len(".html")] + ".txt"


def main():
    written = 0
    for dirpath, _dirs, files in os.walk(PUBLIC):
        rel_dir = os.path.relpath(dirpath, PUBLIC)
        if rel_dir == ".":
            rel_dir = ""
        for name in sorted(files):
            if not name.endswith(".html"):
                continue
            rel = os.path.normpath(os.path.join(rel_dir, name))
            if rel.split(os.sep)[0] == "ansi":
                continue
            out = os.path.join(PUBLIC, "ansi", out_path(rel))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as f:
                f.write(render_page(os.path.join(dirpath, name)))
            written += 1
    print("ansi: %d pages written to %s" % (written, os.path.join(PUBLIC, "ansi")))


if __name__ == "__main__":
    main()