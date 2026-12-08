"""Visual system for the Sapient.AI presentation (Prolong interview).

Single source of truth for colours, typography and 16:9 (13.333 x 7.5 in) geometry.
"""

from __future__ import annotations

from deckkit import Box, Level, TextStyle

# Canvas (16:9 widescreen)
SLIDE_W = 13.333
SLIDE_H = 7.5

# Dark deep-tech palette (hex without # for python-pptx, with # in PALETTE for matplotlib)
PAPER = "0B1120"       # deep obsidian slate ground
SURFACE = "111C30"     # elevated dark card fill
INK = "F8FAFC"         # crisp white titles
BODY_INK = "CBD5E1"    # readable cool silver body text
MUTED = "94A3B8"       # captions, footers, axes
BORDER = "1E293B"      # 1px hairline border

TEAL = "22D3EE"        # primary deep-tech cyan accent
TEAL_SOFT = "0F293A"
TEAL_DARK = "10B981"   # emerald live-status accent
INDIGO = "818CF8"      # AI / automation / orchestration accent
INDIGO_SOFT = "1E1B4B"
AMBER = "F59E0B"       # Human-in-the-Loop validation accent
AMBER_SOFT = "3B2C10"
CORAL = "F87171"       # operational friction / urgency
CORAL_SOFT = "3B1519"
BLUE = "38BDF8"        # storage / API layer

PALETTE = {
    "paper": f"#{PAPER}",
    "surface": f"#{SURFACE}",
    "ink": f"#{INK}",
    "body": f"#{BODY_INK}",
    "muted": f"#{MUTED}",
    "border": f"#{BORDER}",
    "teal": f"#{TEAL}",
    "teal_soft": f"#{TEAL_SOFT}",
    "teal_dark": f"#{TEAL_DARK}",
    "indigo": f"#{INDIGO}",
    "indigo_soft": f"#{INDIGO_SOFT}",
    "amber": f"#{AMBER}",
    "amber_soft": f"#{AMBER_SOFT}",
    "coral": f"#{CORAL}",
    "coral_soft": f"#{CORAL_SOFT}",
    "blue": f"#{BLUE}",
    # figkit standard aliases
    "navy": f"#{INK}",
    "slate": f"#{BODY_INK}",
    "rule": f"#{BORDER}",
    "gold": f"#{AMBER}",
}

COLOURS = {
    "teal": TEAL,
    "indigo": INDIGO,
    "amber": AMBER,
    "coral": CORAL,
    "blue": BLUE,
    "ink": INK,
    "grey": BODY_INK,
}

# Typography
HEAD_FONT = "Maven Pro"
BODY_FONT = "Roboto"

TITLE_COVER = TextStyle(size=38, colour=INK, bold=True, font=HEAD_FONT)
SUB_COVER = TextStyle(size=18, colour=TEAL, bold=False, font=BODY_FONT)
HEAD_SLIDE = TextStyle(size=24, colour=INK, bold=True, font=HEAD_FONT)
SUB_SLIDE = TextStyle(size=13, colour=BODY_INK, italic=False, font=BODY_FONT)
COL_HEAD = TextStyle(size=15, colour=TEAL, bold=True, font=HEAD_FONT)
CAPTION_STYLE = TextStyle(size=10.5, colour=MUTED, italic=False, font=BODY_FONT)
FOOTER_STYLE = TextStyle(size=9.5, colour=MUTED, font=BODY_FONT)

LEVELS = [
    Level(size=14.5, indent_in=0.0, bullet="▪", colour=BODY_INK, bullet_colour=TEAL, space_before=8),
    Level(size=12.5, indent_in=0.35, bullet="›", colour=MUTED, bullet_colour=INDIGO, space_before=4),
]

# Geometry (13.333 x 7.5 in)
MARGIN_X = 0.65
CONTENT_W = SLIDE_W - 2 * MARGIN_X  # 12.033 in

TITLE_BOX = Box(MARGIN_X, 0.42, CONTENT_W, 0.56)
SUB_BOX = Box(MARGIN_X, 1.00, CONTENT_W, 0.36)
FIG_BOX = Box(MARGIN_X, 1.48, CONTENT_W, 5.18)
FIG_BOX_CAPTIONED = Box(MARGIN_X, 1.48, CONTENT_W, 4.82)
CAPTION_BOX = Box(MARGIN_X, 6.42, CONTENT_W, 0.35)
FOOTER_LEFT = Box(MARGIN_X, 6.96, 8.5, 0.30)
FOOTER_RIGHT = Box(SLIDE_W - MARGIN_X - 1.5, 6.96, 1.5, 0.30)

FOOTER_TEXT = "Sapient-AI  |  Entretien Prolong (Right Hand Data & Automation)  |  Ivann KAMDEM POUOKAM"
TALK_MINUTES = 10
WORDS_PER_MINUTE = 135
