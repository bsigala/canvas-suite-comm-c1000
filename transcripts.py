"""Shared transcript helpers for COMM C1000 audio and video.

Every narrated asset in this course is generated from a script stored in
course_data.py, so the transcript is the script itself, word for word.
These helpers render that script as an accessible, collapsible block that
sits directly under each audio player (WCAG 2.1 SC 1.2.1, POCR D2/D3).
"""

import html
import re

# Sentence boundary that does not split after common titles like "Mr."
_SENTENCE_END = re.compile(r"(?<!\bMr\.)(?<!\bMs\.)(?<!\bDr\.)(?<!\bMrs\.)(?<=[.!?])\s+")

# Colors per page theme: (background, border, summary color, text color)
THEMES = {
    "editorial": ("#ffffff", "#e6dfd5", "#8c5e28", "#42403d"),
    "somatic": ("#0B1120", "rgba(217, 119, 6, 0.3)", "#FBBF24", "#CBD5E1"),
}


def paragraphs(text):
    """Split a narration script into readable paragraphs of about 3 sentences."""
    flat = " ".join(text.split())
    sentences = [s for s in _SENTENCE_END.split(flat) if s]
    paras = [" ".join(sentences[i:i + 3]) for i in range(0, len(sentences), 3)]
    return [p for p in paras if p]


def transcript_details(text, label, theme="editorial"):
    """Collapsible transcript block for a page, styled inline for Canvas."""
    bg, border, accent, fg = THEMES[theme]
    body = "\n".join(
        '                    <p style="margin: 0 0 10px 0; color: %s; line-height: 1.6;">%s</p>'
        % (fg, html.escape(p, quote=False))
        for p in paragraphs(text)
    )
    return (
        '                <details style="margin-top: 14px; background-color: %s; border: 1px solid %s; '
        'border-radius: 8px; padding: 12px 16px;">\n'
        '                    <summary style="cursor: pointer; font-weight: 600; color: %s;">'
        "📄 Read the transcript: %s</summary>\n"
        '                    <div style="margin-top: 12px;">\n%s\n                    </div>\n'
        "                </details>\n"
    ) % (bg, border, accent, html.escape(label), body)


def standalone_page(text, title):
    """A full, printable HTML transcript page."""
    body = "\n".join("  <p>%s</p>" % html.escape(p, quote=False) for p in paragraphs(text))
    return (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "<title>Transcript: %s</title>\n"
        "<style>body{max-width:720px;margin:40px auto;padding:0 20px;"
        "font-family:Georgia,serif;line-height:1.7;color:#222}"
        "h1{font-size:1.4rem}p.meta{color:#555;font-size:.9rem}</style>\n"
        "</head>\n<body>\n<main>\n  <h1>Transcript: %s</h1>\n"
        "  <p class=\"meta\">COMM C1000 Public Speaking, Rio Hondo College. "
        "Narrated by Mr. Benjamin Sigala.</p>\n%s\n</main>\n</body>\n</html>\n"
    ) % (html.escape(title), html.escape(title), body)
