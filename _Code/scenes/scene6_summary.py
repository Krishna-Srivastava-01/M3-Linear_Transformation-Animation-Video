"""
Scene 6: SummaryScene
Duration: ~30 seconds
Objective: Summarize the three fundamental takeaways of linear transformations in R²:
1. Linear transformations preserve addition and scaling.
2. Matrix columns represent transformed standard basis vectors.
3. Transforming the basis determines the transformation of the entire space.
Conclude with the thesis: "A matrix is an instruction for transforming space."
Display formal closing credits with configurable student metadata, references,
and explicit AI disclosures (ChatGPT for scripting, Antigravity for animation code).
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from manim import *
from config import (
    COLOR_BG, COLOR_TEXT, COLOR_TEXT_MUTED, COLOR_I_HAT,
    COLOR_J_HAT, COLOR_RESULTANT, COLOR_GRID, COLOR_SHAPE,
    COLOR_CARD_BG, COLOR_CARD_BORDER, STUDENT_NAME,
    STUDENT_ID, COURSE_NAME, PROJECT_TITLE
)


class SummaryScene(Scene):
    def construct(self):
        # 1. Top Section Banner
        banner_box = RoundedRectangle(
            corner_radius=0.12,
            width=13.0,
            height=0.9,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.96,
            stroke_color=COLOR_CARD_BORDER,
            stroke_width=1.5
        ).to_edge(UP, buff=0.3).set_z_index(25)

        banner_title = Text("Summary: What Matrices Actually Do", font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.44)
        banner_sub = Text("Three Core Principles of Linear Transformations", font="sans-serif", color=COLOR_SHAPE).scale(0.40)
        banner_group = VGroup(banner_title, banner_sub).arrange(RIGHT, buff=0.4).move_to(banner_box.get_center()).set_z_index(26)

        self.play(FadeIn(banner_box), FadeIn(banner_group), run_time=1.0)

        # -------------------------------------------------------------
        # PART 1: THREE CORE TAKEAWAYS
        # -------------------------------------------------------------
        takeaways_box = RoundedRectangle(
            corner_radius=0.18,
            width=12.4,
            height=5.4,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.96,
            stroke_color=COLOR_CARD_BORDER,
            stroke_width=1.5
        ).shift(DOWN * 0.35).set_z_index(10)

        # Takeaway 1
        num1 = Text("1", font="sans-serif", weight=BOLD, color=COLOR_SHAPE).scale(0.68)
        t1_head = Text("Preserves Addition & Scaling", font="sans-serif", weight=BOLD, color=COLOR_SHAPE).scale(0.45)
        t1_body = Text("Origin remains fixed: T(0) = 0. Straight lines map to straight lines or collapse into points.", font="sans-serif", color=COLOR_TEXT).scale(0.35)
        t1_col = VGroup(t1_head, t1_body).arrange(DOWN, buff=0.10, aligned_edge=LEFT)
        row1 = VGroup(num1, t1_col).arrange(RIGHT, buff=0.28, aligned_edge=UP)

        # Takeaway 2
        num2 = Text("2", font="sans-serif", weight=BOLD, color=COLOR_I_HAT).scale(0.68)
        t2_head = Text("Columns Are Transformed Basis Vectors", font="sans-serif", weight=BOLD, color=COLOR_I_HAT).scale(0.45)
        t2_body = Text("Column 1 tells you where i-hat lands; Column 2 tells you where j-hat lands.", font="sans-serif", color=COLOR_TEXT).scale(0.37)
        t2_col = VGroup(t2_head, t2_body).arrange(DOWN, buff=0.10, aligned_edge=LEFT)
        row2 = VGroup(num2, t2_col).arrange(RIGHT, buff=0.28, aligned_edge=UP)

        # Takeaway 3
        num3 = Text("3", font="sans-serif", weight=BOLD, color=COLOR_RESULTANT).scale(0.68)
        t3_head = Text("Basis Governs the Entire Space", font="sans-serif", weight=BOLD, color=COLOR_RESULTANT).scale(0.45)
        t3_body = Text("Because v = x·i + y·j, its image is strictly T(v) = x·T(i) + y·T(j).", font="sans-serif", color=COLOR_TEXT).scale(0.37)
        t3_col = VGroup(t3_head, t3_body).arrange(DOWN, buff=0.10, aligned_edge=LEFT)
        row3 = VGroup(num3, t3_col).arrange(RIGHT, buff=0.28, aligned_edge=UP)

        all_rows = VGroup(row1, row2, row3).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        all_rows.move_to(takeaways_box.get_center())

        takeaways_group = VGroup(takeaways_box, all_rows).set_z_index(10)

        self.play(FadeIn(takeaways_box), run_time=0.8)
        self.play(
            LaggedStart(
                FadeIn(row1, shift=RIGHT * 0.25),
                FadeIn(row2, shift=RIGHT * 0.25),
                FadeIn(row3, shift=RIGHT * 0.25),
                lag_ratio=0.35
            ),
            run_time=2.5
        )
        self.wait(8.5)

        # -------------------------------------------------------------
        # PART 2: FINAL THESIS QUOTE
        # -------------------------------------------------------------
        quote_box = RoundedRectangle(
            corner_radius=0.18,
            width=11.2,
            height=2.4,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.98,
            stroke_color=COLOR_RESULTANT,
            stroke_width=2.0
        ).move_to(ORIGIN).set_z_index(30)

        quote_text = Text(
            '"A matrix is an instruction for transforming space."',
            font="sans-serif",
            weight=BOLD,
            color=COLOR_RESULTANT
        ).scale(0.55).move_to(quote_box.get_center())

        quote_group = VGroup(quote_box, quote_text).set_z_index(30)

        # Fade out banner alongside takeaways so the thesis quote commands full focus
        self.play(
            FadeOut(takeaways_group),
            FadeOut(banner_box),
            FadeOut(banner_group),
            FadeIn(quote_group, scale=0.92),
            run_time=1.5
        )
        self.wait(5.5)

        # -------------------------------------------------------------
        # PART 3: CLOSING CREDITS & FORMAL AI DISCLOSURE FRAME
        # -------------------------------------------------------------
        credits_box = RoundedRectangle(
            corner_radius=0.20,
            width=12.4,
            height=5.6,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.98,
            stroke_color=COLOR_CARD_BORDER,
            stroke_width=2.0
        ).move_to(ORIGIN).set_z_index(40)

        credits_title = Text("Assessment Credits & Project Information", font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.54)
        credits_title.next_to(credits_box.get_top(), DOWN, buff=0.25)

        sep1 = Line(LEFT * 5.7, RIGHT * 5.7, stroke_color=COLOR_GRID, stroke_width=1).next_to(credits_title, DOWN, buff=0.18)

        # Column 1: Student Information
        student_header = Text("Student Details", font="sans-serif", weight=BOLD, color=COLOR_SHAPE).scale(0.43)
        student_details = VGroup(
            Text(f"Name: {STUDENT_NAME}", font="sans-serif", weight=SEMIBOLD, color=COLOR_TEXT).scale(0.37),
            Text(f"URN: {STUDENT_ID}", font="sans-serif", color=COLOR_TEXT_MUTED).scale(0.35),
            Text(f"Course: {COURSE_NAME}", font="sans-serif", color=COLOR_TEXT).scale(0.35),
            Text("Topic: Linear Transformations in R²", font="sans-serif", color=COLOR_RESULTANT).scale(0.35),
        ).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        col_student = VGroup(student_header, student_details).arrange(DOWN, buff=0.18, aligned_edge=LEFT)

        # Column 2: References & AI Disclosure
        ref_header = Text("References & Methodology", font="sans-serif", weight=BOLD, color=COLOR_I_HAT).scale(0.43)
        ref_details = VGroup(
            Text("• Grant Sanderson - 3Blue1Brown: Essence of Linear Algebra", font="sans-serif", color=COLOR_TEXT).scale(0.33),
            Text("• Gilbert Strang - Linear Algebra and Its Applications", font="sans-serif", color=COLOR_TEXT).scale(0.33),
            Text("• AI Tooling & Assistance Disclosure:", font="sans-serif", weight=SEMIBOLD, color=COLOR_RESULTANT).scale(0.34),
            Text("  - ChatGPT: planning and storyboard", font="sans-serif", color=COLOR_TEXT_MUTED).scale(0.31),
            Text("  - Google Antigravity: animation code & debugging assistance", font="sans-serif", color=COLOR_TEXT_MUTED).scale(0.31),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        col_ref = VGroup(ref_header, ref_details).arrange(DOWN, buff=0.18, aligned_edge=LEFT)

        credit_cols = VGroup(col_student, col_ref).arrange(RIGHT, buff=0.55, aligned_edge=UP)
        credit_cols.next_to(sep1, DOWN, buff=0.24)

        footer_text = Text(
            "Submitted for Mathematics III(M3) Internal Assessment",
            font="sans-serif",
            weight=SEMIBOLD,
            color=COLOR_SHAPE
        ).scale(0.38)
        footer_text.next_to(credits_box.get_bottom(), UP, buff=0.25)

        closing_credits_group = VGroup(credits_box, credits_title, sep1, credit_cols, footer_text).set_z_index(40)

        self.play(
            FadeOut(quote_group),
            FadeIn(closing_credits_group, scale=0.94),
            run_time=1.8
        )
        self.wait(7.0)

        # Fade out to black
        self.play(FadeOut(closing_credits_group), run_time=1.5)
