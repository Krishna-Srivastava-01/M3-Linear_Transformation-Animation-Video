"""
main.py - Master Scene Controller for M3 Linear Transformations Project
========================================================================
Project Title: What Matrices Actually Do to Space
Course: Mathematics III(M3)
Topic: Linear Transformations in R²

Exposes all six independently renderable Scene classes for Manim Community Edition:
1. HookScene            (~35s) : Hook, shear deformation, title & metadata reveal.
2. ConceptScene         (~40s) : T: R² -> R², Additivity & Homogeneity properties.
3. BasisScene           (~55s) : i-hat, j-hat, vector synthesis v = x*i + y*j, T(v).
4. WorkedExampleScene   (~85s) : Shear matrix A, colored columns, step-by-step arithmetic & geometric match.
5. InterpretationScene  (~55s) : Stretch, 90° rotation, shear gallery, universal invariants & applications.
6. SummaryScene         (~30s) : Three key takeaways, thesis quote, closing credits & AI disclosure.

Total Duration: ~300 seconds (5 minutes).
"""

import sys
import os

# Add directory to Python path for seamless CLI execution
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import (
    STUDENT_NAME, STUDENT_ID, COURSE_NAME,
    PROJECT_TITLE, PROJECT_SUBTITLE,
    DURATION_SCENE_1, DURATION_SCENE_2, DURATION_SCENE_3,
    DURATION_SCENE_4, DURATION_SCENE_5, DURATION_SCENE_6,
    TOTAL_TARGET_DURATION
)

# Import the underlying Scene implementations
from scenes.scene1_hook import HookScene as _HookScene
from scenes.scene2_concept import ConceptScene as _ConceptScene
from scenes.scene3_basis import BasisScene as _BasisScene
from scenes.scene4_worked_example import WorkedExampleScene as _WorkedExampleScene
from scenes.scene5_interpretation import InterpretationScene as _InterpretationScene
from scenes.scene6_summary import SummaryScene as _SummaryScene


# Subclass each Scene so that Manim's module_ops recognizes them as defined within main.py
class HookScene(_HookScene):
    """Scene 1 (~35s): Hook, shear deformation, title sequence and student metadata."""
    pass


class ConceptScene(_ConceptScene):
    """Scene 2 (~40s): T: R² -> R², Additivity & Homogeneity linearity properties."""
    pass


class BasisScene(_BasisScene):
    """Scene 3 (~55s): Standard basis vectors i-hat, j-hat, vector synthesis, and T(v)."""
    pass


class WorkedExampleScene(_WorkedExampleScene):
    """Scene 4 (~85s): Matrix A shear, colored columns, step-by-step arithmetic & geometric match."""
    pass


class InterpretationScene(_InterpretationScene):
    """Scene 5 (~55s): Gallery: Horizontal Stretch, 90° CCW Rotation, Shear, Invariants & Applications."""
    pass


class SummaryScene(_SummaryScene):
    """Scene 6 (~30s): Three key takeaways, thesis quote, closing credits & AI disclosure."""
    pass


__all__ = [
    "HookScene",
    "ConceptScene",
    "BasisScene",
    "WorkedExampleScene",
    "InterpretationScene",
    "SummaryScene",
]


def print_project_info():
    """Prints project overview and timing information for viva and execution."""
    print("=" * 75)
    print(f" {PROJECT_TITLE.upper()} ")
    print(f" {PROJECT_SUBTITLE} ")
    print("=" * 75)
    print(f" Student Name : {STUDENT_NAME}")
    print(f" URN          : {STUDENT_ID}")
    print(f" Course       : {COURSE_NAME}")
    print("-" * 75)
    print(" SCENE ARCHITECTURE & TIMING BUDGET:")
    print(f"  1. HookScene           : ~{DURATION_SCENE_1}s  (Deformation, Title sequence)")
    print(f"  2. ConceptScene        : ~{DURATION_SCENE_2}s  (Linearity: Additivity & Scaling)")
    print(f"  3. BasisScene          : ~{DURATION_SCENE_3}s  (Basis vectors i-hat, j-hat & T(v))")
    print(f"  4. WorkedExampleScene  : ~{DURATION_SCENE_4}s  (Matrix A shear, columns & algebra)")
    print(f"  5. InterpretationScene : ~{DURATION_SCENE_5}s  (Gallery: Stretch, Rotate, Shear)")
    print(f"  6. SummaryScene        : ~{DURATION_SCENE_6}s  (Takeaways, Thesis & Credits)")
    print("-" * 75)
    print(f"  TOTAL TARGET DURATION : ~{TOTAL_TARGET_DURATION} seconds (5.00 minutes)")
    print("=" * 75)
    print("\nRENDER COMMANDS (1080p 30FPS):")
    for scene in __all__:
        print(f"  manim -qh _Code/main.py {scene}")
    print("=" * 75)


if __name__ == "__main__":
    print_project_info()
