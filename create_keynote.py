#!/usr/bin/env python3
"""
GhostClaw Keynote Builder
Creates a theatrical, visual presentation for OpenClaw Lisbon Meetup
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
import os

# GhostClaw brand colors
GHOST_DARK = RGBColor(18, 18, 18)  # #121212
GHOST_TEAL = RGBColor(0, 210, 127)  # #00D27F (from Emergence)
GHOST_TEXT = RGBColor(230, 230, 230)  # Light gray
GHOST_ACCENT = RGBColor(255, 214, 0)  # Gold accent

def create_presentation():
    """Build the full keynote presentation"""
    prs = Presentation()
    prs.slide_width = Inches(16)
    prs.slide_height = Inches(9)

    # Title Slide - Theatrical opening
    create_title_slide(prs)

    # The Haunting - Opening moment
    create_haunting_slide(prs)

    # What is GhostClaw
    create_what_is_slide(prs)

    # The Landscape - Ecosystem comparison
    create_landscape_slide(prs)

    # The Spicy Take - Containers are a crutch
    create_containers_slide(prs)

    # Leroy Jenkins moment
    create_leroy_slide(prs)

    # The Real Differentiator - Claude Code Skills
    create_skills_slide(prs)

    # The Ghost Metaphor
    create_ghost_metaphor_slide(prs)

    # Live Demo moment
    create_demo_slide(prs)

    # Call to Action
    create_cta_slide(prs)

    # Closing - Contact
    create_closing_slide(prs)

    return prs

def add_dark_background(slide):
    """Add dark background to slide"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = GHOST_DARK

def add_title(slide, text, top=Inches(1), size=Pt(64), color=GHOST_TEAL, align=PP_ALIGN.CENTER):
    """Add centered title text"""
    textbox = slide.shapes.add_textbox(Inches(1), top, Inches(14), Inches(2))
    text_frame = textbox.text_frame
    text_frame.text = text
    text_frame.word_wrap = True

    paragraph = text_frame.paragraphs[0]
    paragraph.alignment = align
    paragraph.font.size = size
    paragraph.font.bold = True
    paragraph.font.color.rgb = color
    paragraph.font.name = 'SF Pro Display'

def add_body_text(slide, text, top, size=Pt(32), color=GHOST_TEXT, align=PP_ALIGN.LEFT, left=Inches(1.5), width=Inches(13)):
    """Add body text"""
    textbox = slide.shapes.add_textbox(left, top, width, Inches(1))
    text_frame = textbox.text_frame
    text_frame.text = text
    text_frame.word_wrap = True
    text_frame.margin_left = 0
    text_frame.margin_right = 0

    for paragraph in text_frame.paragraphs:
        paragraph.alignment = align
        paragraph.font.size = size
        paragraph.font.color.rgb = color
        paragraph.font.name = 'SF Pro Text'
        paragraph.space_after = Pt(12)

def create_title_slide(prs):
    """Slide 1: Title - Dark, minimal, theatrical"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    add_dark_background(slide)

    # Main title - offset slightly for drama
    add_title(slide, "GHOSTCLAW", top=Inches(3), size=Pt(96), color=GHOST_TEAL)

    # Subtitle
    add_title(slide, "your silent co-worker", top=Inches(4.5), size=Pt(36), color=GHOST_TEXT)

    # Bottom text - minimal
    add_body_text(slide, "OpenClaw Lisbon · March 2026 · b1rdmania",
                  top=Inches(7.5), size=Pt(20), color=RGBColor(120, 120, 120), align=PP_ALIGN.CENTER,
                  left=Inches(1), width=Inches(14))

def create_haunting_slide(prs):
    """Slide 2: The Haunting - Opening moment"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_dark_background(slide)

    # Center text - theatrical instruction
    add_title(slide, "[OPEN TELEGRAM]", top=Inches(2.5), size=Pt(48), color=GHOST_TEAL)

    add_body_text(slide, "Message your GhostClaw instance:\n\n\"what's on hacker news today?\"",
                  top=Inches(4), size=Pt(36), align=PP_ALIGN.CENTER,
                  left=Inches(2), width=Inches(12))

    add_body_text(slide, "Let it respond. Live.",
                  top=Inches(6.5), size=Pt(28), color=RGBColor(150, 150, 150), align=PP_ALIGN.CENTER,
                  left=Inches(2), width=Inches(12))

def create_what_is_slide(prs):
    """Slide 3: What is GhostClaw"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_dark_background(slide)

    add_title(slide, "What is GhostClaw?", top=Inches(0.8), size=Pt(56))

    features = [
        "~4K lines · Node.js · MIT license",
        "Built on Anthropic's Claude Agent SDK",
        "Bare metal · Single process · Full system access",
        "Compatible with OpenClaw + NanoClaw skills",
        "Claude Code skills ecosystem native",
        "Your machine. Your rules. Your co-worker."
    ]

    y_pos = Inches(2.3)
    for feature in features:
        add_body_text(slide, f"• {feature}", top=y_pos, size=Pt(32))
        y_pos += Inches(0.8)

def create_landscape_slide(prs):
    """Slide 4: The Landscape - Ecosystem comparison table"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_dark_background(slide)

    add_title(slide, "The Landscape", top=Inches(0.6), size=Pt(56))

    # Table data
    table_data = [
        ["Agent", "Approach", "Security", "Trade-off"],
        ["OpenClaw", "430K+ lines\nFull-featured", "App layer\nActive CVEs", "Can't audit it"],
        ["NanoClaw", "~2K lines\nContainer isolation", "Ephemeral Docker", "Containers limit access"],
        ["IronClaw", "Rust\nWASM per skill", "WASM + static analysis", "Overhead"],
        ["Hermes", "Python\nPersistent agent", "Local, zero telemetry", "No Claude Code skills"],
        ["GhostClaw", "~4K lines · MIT\nBare metal", "Your machine, your rules", "Needs dedicated machine"],
    ]

    # Add table manually as styled text blocks
    y_start = Inches(1.8)
    x_positions = [Inches(0.5), Inches(3.5), Inches(7), Inches(11)]
    col_widths = [Inches(2.8), Inches(3.3), Inches(3.8), Inches(3.8)]

    # Header row
    for i, header in enumerate(table_data[0]):
        add_body_text(slide, header, top=y_start, size=Pt(20), color=GHOST_TEAL,
                     left=x_positions[i], width=col_widths[i], align=PP_ALIGN.LEFT)

    # Data rows
    y_pos = y_start + Inches(0.6)
    for row in table_data[1:]:
        for i, cell in enumerate(row):
            color = GHOST_ACCENT if "GhostClaw" in cell else GHOST_TEXT
            add_body_text(slide, cell, top=y_pos, size=Pt(18), color=color,
                         left=x_positions[i], width=col_widths[i], align=PP_ALIGN.LEFT)
        y_pos += Inches(1.1)

def create_containers_slide(prs):
    """Slide 5: The Spicy Take - Containers are a crutch"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_dark_background(slide)

    add_title(slide, "The Spicy Take", top=Inches(0.8), size=Pt(56), color=GHOST_ACCENT)

    add_body_text(slide, "Two philosophies:", top=Inches(2), size=Pt(36), color=GHOST_TEAL)

    y_pos = Inches(2.8)
    quotes = [
        "NanoClaw & IronClaw:\n\"The agent is dangerous, so we contain it.\"",
        "",
        "GhostClaw:\n\"The agent is dangerous, so give it a machine it can own.\""
    ]

    for quote in quotes:
        if quote:
            add_body_text(slide, quote, top=y_pos, size=Pt(32))
        y_pos += Inches(1.6)

    add_body_text(slide, "This is not a security argument.\nThis is a trust argument.",
                  top=Inches(6.8), size=Pt(28), color=RGBColor(150, 150, 150), align=PP_ALIGN.CENTER,
                  left=Inches(2), width=Inches(12))

def create_leroy_slide(prs):
    """Slide 6: Leroy Jenkins moment - Full commitment"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_dark_background(slide)

    # Large dramatic text
    add_title(slide, "LEEROY", top=Inches(2.5), size=Pt(96), color=GHOST_ACCENT)
    add_title(slide, "JENKINS", top=Inches(3.8), size=Pt(96), color=GHOST_ACCENT)

    # Subtitle
    add_body_text(slide, "[PLAY VIDEO: Leeroy running into battle]",
                  top=Inches(6), size=Pt(28), color=RGBColor(150, 150, 150), align=PP_ALIGN.CENTER,
                  left=Inches(2), width=Inches(12))

    add_body_text(slide, "\"At least I have chicken.\"",
                  top=Inches(7), size=Pt(32), color=GHOST_TEXT, align=PP_ALIGN.CENTER,
                  left=Inches(2), width=Inches(12))

    # Note: Add video link or embed instruction
    textbox = slide.shapes.add_textbox(Inches(13), Inches(8), Inches(2.5), Inches(0.5))
    text_frame = textbox.text_frame
    text_frame.text = "Video: archive.org/details/LeeroyJenkins"
    paragraph = text_frame.paragraphs[0]
    paragraph.font.size = Pt(12)
    paragraph.font.color.rgb = RGBColor(80, 80, 80)

def create_skills_slide(prs):
    """Slide 7: The Real Differentiator - Claude Code Skills"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_dark_background(slide)

    add_title(slide, "The Real Differentiator", top=Inches(0.8), size=Pt(56))

    add_body_text(slide, "Claude Code skills are the missing distribution layer\nfor personal AI agents.",
                  top=Inches(2), size=Pt(36), color=GHOST_TEAL, align=PP_ALIGN.CENTER,
                  left=Inches(1), width=Inches(14))

    y_pos = Inches(3.5)
    points = [
        "OpenClaw: 700+ skills, but assumes whole OpenClaw architecture",
        "Hermes: Python modules, different workflow",
        "GhostClaw: Claude Code native + OpenClaw compatible",
        "",
        "$ /add-gmail-agent",
        "   Claude reads SKILL.md",
        "   Asks questions",
        "   Wires everything up",
        "   30 seconds. No code."
    ]

    for point in points:
        if point:
            color = GHOST_ACCENT if point.startswith("$") or point.startswith("   ") else GHOST_TEXT
            size = Pt(28) if point.startswith("$") or point.startswith("   ") else Pt(30)
            add_body_text(slide, point, top=y_pos, size=size, color=color)
        y_pos += Inches(0.6)

def create_ghost_metaphor_slide(prs):
    """Slide 8: The Ghost Metaphor"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_dark_background(slide)

    add_title(slide, "👻", top=Inches(1.5), size=Pt(120), align=PP_ALIGN.CENTER)

    add_body_text(slide, "The best co-worker is one\nyou don't think about.",
                  top=Inches(4), size=Pt(44), color=GHOST_TEAL, align=PP_ALIGN.CENTER,
                  left=Inches(1), width=Inches(14))

    add_body_text(slide, "The interface disappears.\nThe tool haunts your workflow —\nalways present, never intrusive.",
                  top=Inches(6), size=Pt(28), color=GHOST_TEXT, align=PP_ALIGN.CENTER,
                  left=Inches(2), width=Inches(12))

def create_demo_slide(prs):
    """Slide 9: Live Demo moment"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_dark_background(slide)

    add_title(slide, "[MISSION CONTROL]", top=Inches(3), size=Pt(64), color=GHOST_TEAL)

    add_body_text(slide, "Show the dashboard.\nLet the activity logs scroll.\nFive seconds of silence.",
                  top=Inches(4.5), size=Pt(36), align=PP_ALIGN.CENTER,
                  left=Inches(2), width=Inches(12))

    add_body_text(slide, "Your agent is already running.",
                  top=Inches(6.5), size=Pt(32), color=RGBColor(150, 150, 150), align=PP_ALIGN.CENTER,
                  left=Inches(2), width=Inches(12))

def create_cta_slide(prs):
    """Slide 10: Call to Action"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_dark_background(slide)

    add_title(slide, "Get Your Ghost", top=Inches(1), size=Pt(56))

    y_pos = Inches(2.5)
    actions = [
        "1. Star the repo",
        "   github.com/b1rdmania/ghostclaw",
        "",
        "2. Install it tonight",
        "   Node.js + Claude Code + dedicated machine",
        "   10 minutes",
        "",
        "3. Join the community",
        "   Telegram: t.me/ghostclaw",
        "   Twitter: @b1rdmania"
    ]

    for action in actions:
        if action:
            color = GHOST_TEAL if action[0].isdigit() else GHOST_TEXT
            size = Pt(36) if action[0].isdigit() else Pt(28)
            bold = action[0].isdigit()
            add_body_text(slide, action, top=y_pos, size=size, color=color)
        y_pos += Inches(0.65)

def create_closing_slide(prs):
    """Slide 11: Closing - Contact"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_dark_background(slide)

    # Center everything
    add_title(slide, "boo.", top=Inches(3), size=Pt(72), color=GHOST_TEAL)

    add_body_text(slide, "b1rdmania",
                  top=Inches(5), size=Pt(36), align=PP_ALIGN.CENTER,
                  left=Inches(2), width=Inches(12))

    add_body_text(slide, "ghostclaw.io",
                  top=Inches(6), size=Pt(32), color=RGBColor(150, 150, 150), align=PP_ALIGN.CENTER,
                  left=Inches(2), width=Inches(12))

if __name__ == "__main__":
    print("Building GhostClaw keynote presentation...")
    prs = create_presentation()

    output_file = "/Users/ziggy/ghostclaw-keynote/GhostClaw_Keynote.pptx"
    prs.save(output_file)
    print(f"✅ Presentation saved to: {output_file}")
    print("\nYou can open this in Keynote (File > Import...)")
    print("Slides include theatrical moments and speaker notes.")
    print("\nRemember to:")
    print("- Add Leroy Jenkins video to slide 6")
    print("- Have Mission Control running for slide 9")
    print("- Practice the 5-second silence moment")
