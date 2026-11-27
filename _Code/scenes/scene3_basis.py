"""
Scene 3: BasisScene
Duration: ~55 seconds
Objective: Explain how any vector v = (2, 1) is formed as a linear combination of
the standard basis vectors i-hat = (1, 0) and j-hat = (0, 1) using tip-to-tail addition,
generalize to v = x*i-hat + y*j-hat, and reveal the foundational principle:
T(v) = x*T(i-hat) + y*T(j-hat).
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from manim import *
from config import (
    COLOR_BG, COLOR_TEXT, COLOR_TEXT_MUTED, COLOR_I_HAT,
    COLOR_J_HAT, COLOR_RESULTANT, COLOR_GRID, COLOR_SHAPE,
    COLOR_CARD_BG, COLOR_CARD_BORDER, create_custom_plane
)


class BasisScene(Scene):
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
        ).to_edge(UP, buff=0.3).set_z_index(20)

        banner_title = Text("Visual Intuition: The Standard Basis", font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.45)
        banner_sub = MathTex(r"\hat{\mathbf{i}} = \begin{bmatrix} 1 \\ 0 \end{bmatrix},\quad \hat{\mathbf{j}} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}", color=COLOR_SHAPE).scale(0.7)
        banner_group = VGroup(banner_title, banner_sub).arrange(RIGHT, buff=0.4).move_to(banner_box.get_center()).set_z_index(21)

        self.play(FadeIn(banner_box), FadeIn(banner_group), run_time=1.2)

        # 2. Base Coordinate Plane
        plane = create_custom_plane(
            x_range=(-7, 7, 1),
            y_range=(-4, 4, 1),
            x_length=14,
            y_length=8
        ).set_z_index(0)
        self.play(Create(plane), run_time=1.5)

        # 3. HUD Card for Basis Definition & Linear Combinations
        hud_box = RoundedRectangle(
            corner_radius=0.15,
            width=5.4,
            height=3.4,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.96,
            stroke_color=COLOR_CARD_BORDER,
            stroke_width=1.5
        ).to_corner(UL, buff=0.4).shift(DOWN * 0.65).set_z_index(20)

        hud_title = Text("Basis Decomposition", font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.38)
        hud_title.next_to(hud_box.get_top(), DOWN, buff=0.20)

        hud_step1 = MathTex(
            r"\hat{\mathbf{i}} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}",
            r",\quad",
            r"\hat{\mathbf{j}} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}"
        ).scale(0.70)
        hud_step1[0].set_color(COLOR_I_HAT)
        hud_step1[1].set_color(COLOR_TEXT)
        hud_step1[2].set_color(COLOR_J_HAT)
        hud_step1.next_to(hud_title, DOWN, buff=0.20)

        hud_step2 = MathTex(
            r"\mathbf{v} = 2\hat{\mathbf{i}} + 1\hat{\mathbf{j}} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}",
            color=COLOR_RESULTANT
        ).scale(0.72)
        hud_step2.next_to(hud_step1, DOWN, buff=0.22)

        hud_general = MathTex(
            r"\mathbf{v} = x\hat{\mathbf{i}} + y\hat{\mathbf{j}}",
            color=COLOR_TEXT
        ).scale(0.72)
        hud_general.next_to(hud_step2, DOWN, buff=0.22)

        hud_content = VGroup(hud_box, hud_title, hud_step1).set_z_index(20)
        self.play(FadeIn(hud_content, shift=RIGHT * 0.3), run_time=1.2)

        # 4. Animate Basis Vectors in Space
        vec_i = Arrow(ORIGIN, [1, 0, 0], buff=0, color=COLOR_I_HAT, stroke_width=5).set_z_index(5)
        label_i = MathTex(r"\hat{\mathbf{i}}", color=COLOR_I_HAT).scale(0.75).next_to([0.5, 0, 0], DOWN, buff=0.18).set_z_index(10)
        label_i.add_background_rectangle(color=COLOR_BG, opacity=0.85, buff=0.06)

        vec_j = Arrow(ORIGIN, [0, 1, 0], buff=0, color=COLOR_J_HAT, stroke_width=5).set_z_index(5)
        label_j = MathTex(r"\hat{\mathbf{j}}", color=COLOR_J_HAT).scale(0.75).next_to([0, 0.5, 0], LEFT, buff=0.18).set_z_index(10)
        label_j.add_background_rectangle(color=COLOR_BG, opacity=0.85, buff=0.06)

        self.play(GrowArrow(vec_i), FadeIn(label_i), run_time=1.5)
        self.play(GrowArrow(vec_j), FadeIn(label_j), run_time=1.5)
        self.wait(4.0)

        # 5. Form Vector v = (2, 1) using tip-to-tail
        self.play(FadeIn(hud_step2, shift=UP * 0.2), run_time=1.0)

        # Second copy of i-hat along x-axis from (1,0) to (2,0)
        vec_i2 = Arrow([1, 0, 0], [2, 0, 0], buff=0, color=COLOR_I_HAT, stroke_width=4.5).set_z_index(5)
        brace_2i = BraceBetweenPoints([0, -0.05, 0], [2, -0.05, 0], direction=DOWN, color=COLOR_I_HAT).set_z_index(10)
        brace_label = brace_2i.get_text(r"$2\hat{\mathbf{i}}$").scale(0.65).set_color(COLOR_I_HAT).set_z_index(10)
        brace_label.add_background_rectangle(color=COLOR_BG, opacity=0.85, buff=0.05)

        self.play(
            GrowArrow(vec_i2),
            FadeIn(brace_2i),
            FadeIn(brace_label),
            FadeOut(label_i),
            run_time=2.0
        )
        self.wait(3.5)

        # Copy of j-hat moving to the tip of 2*i-hat: from [2, 0, 0] to [2, 1, 0]
        vec_j_shift = Arrow([2, 0, 0], [2, 1, 0], buff=0, color=COLOR_J_HAT, stroke_width=4.5).set_z_index(5)
        label_j_shift = MathTex(r"1\hat{\mathbf{j}}", color=COLOR_J_HAT).scale(0.7).next_to([2, 0.5, 0], RIGHT, buff=0.15).set_z_index(10)
        label_j_shift.add_background_rectangle(color=COLOR_BG, opacity=0.85, buff=0.05)

        self.play(
            TransformFromCopy(vec_j, vec_j_shift),
            FadeIn(label_j_shift),
            run_time=2.0
        )
        self.wait(3.0)

        # Resultant Vector v = 2*i + 1*j from (0,0) to (2,1)
        vec_v = Arrow(ORIGIN, [2, 1, 0], buff=0, color=COLOR_RESULTANT, stroke_width=5.5).set_z_index(7)
        label_v = MathTex(r"\mathbf{v} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}", color=COLOR_RESULTANT).scale(0.75)
        label_v.next_to([2, 1, 0], UR, buff=0.15).set_z_index(10)
        label_v.add_background_rectangle(color=COLOR_BG, opacity=0.85, buff=0.06)

        self.play(GrowArrow(vec_v), FadeIn(label_v), run_time=2.0)
        self.wait(3.5)

        # 6. Generalize to v = x*i + y*j
        self.play(FadeIn(hud_general, shift=UP * 0.2), run_time=1.2)
        self.wait(4.5)

        # 7. Reveal the Linearity Bridge: T(v) = x*T(i) + y*T(j)
        # Transform HUD card into the Grand Principle Card
        grand_box = RoundedRectangle(
            corner_radius=0.18,
            width=6.0,
            height=3.6,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.97,
            stroke_color=COLOR_RESULTANT,
            stroke_width=2.0
        ).to_corner(UL, buff=0.4).shift(DOWN * 0.60).set_z_index(22)

        grand_title = Text("The Core Principle of Linear Algebra", font="sans-serif", weight=BOLD, color=COLOR_RESULTANT).scale(0.36)
        grand_title.next_to(grand_box.get_top(), DOWN, buff=0.22)

        eq_lin1 = MathTex(
            r"T(\mathbf{v}) = T(x\hat{\mathbf{i}} + y\hat{\mathbf{j}})",
            color=COLOR_TEXT
        ).scale(0.70)
        eq_lin1.next_to(grand_title, DOWN, buff=0.22)

        eq_lin2 = MathTex(
            r"T(\mathbf{v}) = x\,T(\hat{\mathbf{i}}) + y\,T(\hat{\mathbf{j}})",
            color=COLOR_RESULTANT
        ).scale(0.85)
        eq_lin2.next_to(eq_lin1, DOWN, buff=0.25)

        principle_highlight = SurroundingRectangle(eq_lin2, color=COLOR_RESULTANT, buff=0.12, stroke_width=1.5)

        grand_desc = Text(
            "Transform the basis, and you transform all of space!",
            font="sans-serif", weight=SEMIBOLD, color=COLOR_TEXT_MUTED
        ).scale(0.33)
        grand_desc.next_to(eq_lin2, DOWN, buff=0.30)

        grand_group = VGroup(grand_box, grand_title, eq_lin1, eq_lin2, principle_highlight, grand_desc).set_z_index(22)

        self.play(
            FadeOut(VGroup(hud_box, hud_title, hud_step1, hud_step2, hud_general)),
            FadeIn(grand_group, scale=0.95),
            run_time=2.2
        )
        self.wait(5.0)

        # 8. Bottom Takeaway Banner
        takeaway_box = RoundedRectangle(
            corner_radius=0.12,
            width=12.2,
            height=1.0,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.96,
            stroke_color=COLOR_I_HAT,
            stroke_width=1.5
        ).to_edge(DOWN, buff=0.45).set_z_index(25)

        takeaway_text = Text(
            "Every vector's destination is locked to where i-hat and j-hat land.",
            font="sans-serif", weight=BOLD, color=COLOR_TEXT
        ).scale(0.40).move_to(takeaway_box.get_center()).set_z_index(26)

        takeaway_group = VGroup(takeaway_box, takeaway_text).set_z_index(25)
        self.play(FadeIn(takeaway_group, shift=UP * 0.3), run_time=1.2)
        self.wait(11.5)

        # Fade out Scene
        self.play(
            FadeOut(banner_box),
            FadeOut(banner_group),
            FadeOut(grand_group),
            FadeOut(takeaway_group),
            FadeOut(VGroup(plane, vec_i, vec_j, label_j, vec_i2, brace_2i, brace_label, vec_j_shift, label_j_shift, vec_v, label_v)),
            run_time=1.5
        )
