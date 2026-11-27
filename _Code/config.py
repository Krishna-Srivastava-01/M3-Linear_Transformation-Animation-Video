"""
config.py - Central Configuration and Styling for M3 Linear Transformations Animation
====================================================================================
Configurable metadata for student assessment, color palette, resolution, and
shared mathematical animation utilities.
"""

from manim import *

# ==========================================
# CONFIGURABLE STUDENT & COURSE METADATA
# ==========================================
STUDENT_NAME = "Krishna Srivastava"
STUDENT_ID = "E25B070641"
COURSE_NAME = "Mathematics III(M3)"
PROJECT_TITLE = "What Matrices Actually Do to Space"
PROJECT_SUBTITLE = "Understanding Linear Transformations in R²"

# ==========================================
# 3BLUE1BROWN INSPIRED COLOR PALETTE
# ==========================================
COLOR_BG = "#0D1117"           # Dark slate background
COLOR_TEXT = "#F8FAFC"         # Primary text (clean off-white)
COLOR_TEXT_MUTED = "#94A3B8"   # Secondary text / subtle labels
COLOR_I_HAT = "#4ADE80"        # First basis vector i-hat / Column 1 (emerald green)
COLOR_J_HAT = "#F87171"        # Second basis vector j-hat / Column 2 (coral red)
COLOR_RESULTANT = "#FACC15"    # Example / Resultant vector v, T(v) (amber/gold)
COLOR_GRID = "#334155"         # Subtle background grid lines
COLOR_SHAPE = "#60A5FA"        # Highlighted geometric shapes (sky blue)
COLOR_CARD_BG = "#161B22"      # HUD card background
COLOR_CARD_BORDER = "#30363D"  # HUD card border

# ==========================================
# SCENE TARGET DURATIONS (seconds)
# ==========================================
DURATION_SCENE_1 = 35.0   # HookScene
DURATION_SCENE_2 = 40.0   # ConceptScene
DURATION_SCENE_3 = 55.0   # BasisScene
DURATION_SCENE_4 = 85.0   # WorkedExampleScene
DURATION_SCENE_5 = 55.0   # InterpretationScene
DURATION_SCENE_6 = 30.0   # SummaryScene
TOTAL_TARGET_DURATION = 300.0


# ==========================================
# REUSABLE GEOMETRIC & UI BUILDER UTILITIES
# ==========================================
def create_custom_plane(
    x_range=(-7, 7, 1),
    y_range=(-4, 4, 1),
    x_length=14,
    y_length=8,
    include_numbers=False,
    faded_line_ratio=1,
):
    """
    Creates a styled NumberPlane adhering to the project's color palette.
    Subtle grid lines prevent visual distraction while providing clear spatial cues.
    """
    plane = NumberPlane(
        x_range=x_range,
        y_range=y_range,
        x_length=x_length,
        y_length=y_length,
        background_line_style={
            "stroke_color": COLOR_GRID,
            "stroke_width": 1.5,
            "stroke_opacity": 0.6,
        },
        faded_line_ratio=faded_line_ratio,
        axis_config={
            "stroke_color": COLOR_TEXT_MUTED,
            "stroke_width": 2.0,
            "include_numbers": include_numbers,
            "include_tip": True,
            "tip_width": 0.18,
            "tip_height": 0.18,
        },
    )
    return plane


def create_basis_vector(coords, color, label_str=None, label_direction=UP + RIGHT):
    """
    Creates a styled Vector with an optional mathematical label.
    """
    vec = Vector(coords, color=color, stroke_width=4.5, max_tip_length_to_length_ratio=0.25)
    if label_str:
        label = MathTex(label_str, color=color).scale(0.8)
        label.next_to(vec.get_end(), label_direction, buff=0.15)
        # Add subtle dark background behind label for legibility over grid lines
        label.add_background_rectangle(color=COLOR_BG, opacity=0.8, buff=0.08)
        return VGroup(vec, label)
    return vec


def create_hud_card(width=4.5, height=2.5, title=None, border_color=COLOR_CARD_BORDER):
    """
    Creates a sleek floating HUD card with rounded corners for equations and explanations.
    """
    card_bg = RoundedRectangle(
        corner_radius=0.15,
        width=width,
        height=height,
        fill_color=COLOR_CARD_BG,
        fill_opacity=0.92,
        stroke_color=border_color,
        stroke_width=1.5,
    )
    group = VGroup(card_bg)
    if title:
        title_text = Text(title, font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.45)
        title_text.next_to(card_bg.get_top(), DOWN, buff=0.2)
        group.add(title_text)
    return group
