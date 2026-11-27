"""
Scene 4: WorkedExampleScene
Duration: ~85 seconds
Objective: Deep dive into the transformation matrix A = [[1, 1], [0, 1]]:
1. Color-code matrix columns with basis vectors:
   Column 1 (green): A(1, 0) = (1, 0)
   Column 2 (red):   A(0, 1) = (1, 1)
2. Animate the basis vectors and coordinate grid simultaneously, keeping the origin fixed.
3. Show algebraic matrix multiplication step-by-step for v = (2, 1) resulting in (3, 1).
4. Verify geometrically: 2*(1, 0) + 1*(1, 1) = (3, 1).
5. Use a clear split-screen layout connecting algebra with geometry.
6. Formally label the transformation as a Horizontal Shear.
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


class WorkedExampleScene(Scene):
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

        banner_title = Text("Worked Example: Horizontal Shear", font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.45)
        banner_matrix = MathTex(
            r"A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}",
            color=COLOR_SHAPE
        ).scale(0.7)
        banner_group = VGroup(banner_title, banner_matrix).arrange(RIGHT, buff=0.4).move_to(banner_box.get_center()).set_z_index(26)

        self.play(FadeIn(banner_box), FadeIn(banner_group), run_time=1.2)

        # -------------------------------------------------------------
        # SPLIT-SCREEN SETUP: LEFT = ALGEBRA HUD, RIGHT = GEOMETRY PLANE
        # -------------------------------------------------------------
        # 2. Right Side: Coordinate Plane & Geometric Objects
        plane = create_custom_plane(
            x_range=(-2, 5, 1),
            y_range=(-2, 3, 1),
            x_length=6.8,
            y_length=5.6
        ).shift(RIGHT * 3.3 + DOWN * 0.45).set_z_index(0)

        origin = plane.c2p(0, 0)

        # Unit Square
        square = Polygon(
            origin,
            plane.c2p(1, 0),
            plane.c2p(1, 1),
            plane.c2p(0, 1),
            stroke_color=COLOR_SHAPE,
            stroke_width=2.5,
            fill_color=COLOR_SHAPE,
            fill_opacity=0.25
        ).set_z_index(2)

        # Basis Vectors & Example Vector v = (2, 1)
        vec_i = Arrow(origin, plane.c2p(1, 0), buff=0, color=COLOR_I_HAT, stroke_width=5).set_z_index(6)
        label_i = MathTex(r"\hat{\mathbf{i}}", color=COLOR_I_HAT).scale(0.7).next_to(plane.c2p(1, 0), DOWN, buff=0.12).set_z_index(10)
        label_i.add_background_rectangle(color=COLOR_BG, opacity=0.85, buff=0.05)

        vec_j = Arrow(origin, plane.c2p(0, 1), buff=0, color=COLOR_J_HAT, stroke_width=5).set_z_index(6)
        label_j = MathTex(r"\hat{\mathbf{j}}", color=COLOR_J_HAT).scale(0.7).next_to(plane.c2p(0, 1), LEFT, buff=0.12).set_z_index(10)
        label_j.add_background_rectangle(color=COLOR_BG, opacity=0.85, buff=0.05)

        vec_v = Arrow(origin, plane.c2p(2, 1), buff=0, color=COLOR_RESULTANT, stroke_width=5).set_z_index(7)
        label_v = MathTex(r"\mathbf{v} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}", color=COLOR_RESULTANT).scale(0.68)
        label_v.next_to(plane.c2p(2, 1), UR, buff=0.12).set_z_index(10)
        label_v.add_background_rectangle(color=COLOR_BG, opacity=0.85, buff=0.05)

        # 3. Left Side: Algebra HUD Card
        left_box = RoundedRectangle(
            corner_radius=0.15,
            width=6.0,
            height=6.25,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.96,
            stroke_color=COLOR_CARD_BORDER,
            stroke_width=1.5
        ).to_edge(LEFT, buff=0.4).shift(DOWN * 0.48).set_z_index(20)

        left_title = Text("Algebraic Column Tracking", font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.45)
        left_title.next_to(left_box.get_top(), DOWN, buff=0.18)

        # Show Matrix Columns and their basis vector associations
        a_label = MathTex(r"A =", color=COLOR_TEXT).scale(0.80)
        mat_mobject = Matrix([["1", "1"], ["0", "1"]]).scale(0.80)
        mat_mobject.get_columns()[0].set_color(COLOR_I_HAT)
        mat_mobject.get_columns()[1].set_color(COLOR_J_HAT)
        matrix_labeled = VGroup(a_label, mat_mobject).arrange(RIGHT, buff=0.15)
        matrix_labeled.next_to(left_title, DOWN, buff=0.18).set_z_index(21)

        # Labels explaining the columns
        col1_desc = MathTex(
            r"T(\hat{\mathbf{i}}) = A\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}",
            color=COLOR_I_HAT
        ).scale(0.74)

        col2_desc = MathTex(
            r"T(\hat{\mathbf{j}}) = A\begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}",
            color=COLOR_J_HAT
        ).scale(0.74)

        cols_group = VGroup(col1_desc, col2_desc).arrange(DOWN, buff=0.18, aligned_edge=LEFT)

        col_header = MathTex(
            r"\text{Col 1: } T(\hat{\mathbf{i}}) \quad\quad \text{Col 2: } T(\hat{\mathbf{j}})",
            color=COLOR_TEXT_MUTED
        ).scale(0.62).next_to(matrix_labeled, DOWN, buff=0.15).set_z_index(21)

        cols_group.next_to(col_header, DOWN, buff=0.16, aligned_edge=LEFT).set_z_index(21)

        left_hud_init = VGroup(left_box, left_title).set_z_index(20)

        # Reveal plane, square, vectors, and left HUD
        self.play(Create(plane), FadeIn(left_hud_init), run_time=1.8)
        self.play(
            FadeIn(square),
            GrowArrow(vec_i), FadeIn(label_i),
            GrowArrow(vec_j), FadeIn(label_j),
            GrowArrow(vec_v), FadeIn(label_v),
            run_time=2.2
        )
        self.wait(2.5)

        self.play(FadeIn(matrix_labeled), run_time=1.2)
        self.play(FadeIn(col_header), run_time=1.0)
        self.play(
            LaggedStart(
                FadeIn(col1_desc, shift=RIGHT * 0.2),
                FadeIn(col2_desc, shift=RIGHT * 0.2),
                lag_ratio=0.3
            ),
            run_time=2.2
        )
        self.wait(6.0)

        # -------------------------------------------------------------
        # SIMULTANEOUS TRANSFORMATION OF GRID, SQUARE, BASIS VECTORS
        # -------------------------------------------------------------
        shear_matrix = [[1, 1], [0, 1]]

        label_Ti = MathTex(r"T(\hat{\mathbf{i}}) = \begin{bmatrix} 1 \\ 0 \end{bmatrix}", color=COLOR_I_HAT).scale(0.68)
        label_Ti.next_to(plane.c2p(1, 0), DOWN, buff=0.15).set_z_index(10)
        label_Ti.add_background_rectangle(color=COLOR_BG, opacity=0.85, buff=0.05)

        label_Tj = MathTex(r"T(\hat{\mathbf{j}}) = \begin{bmatrix} 1 \\ 1 \end{bmatrix}", color=COLOR_J_HAT).scale(0.68)
        label_Tj.next_to(plane.c2p(1, 1), UP, buff=0.14).shift(LEFT * 0.35).set_z_index(10)
        label_Tj.add_background_rectangle(color=COLOR_BG, opacity=0.85, buff=0.05)

        label_Tv = MathTex(r"T(\mathbf{v}) = \begin{bmatrix} 3 \\ 1 \end{bmatrix}", color=COLOR_RESULTANT).scale(0.68)
        label_Tv.next_to(plane.c2p(3, 1), UP, buff=0.26).set_z_index(10)
        label_Tv.add_background_rectangle(color=COLOR_BG, opacity=0.85, buff=0.05)

        shear_announcement = Text(
            "Transforming space: Origin stays fixed!",
            font="sans-serif", weight=SEMIBOLD, color=COLOR_SHAPE
        ).scale(0.42).next_to(plane, UP, buff=0.15).set_z_index(15)

        self.play(FadeIn(shear_announcement), run_time=0.8)

        # Execute simultaneous transformation using about_point=origin
        self.play(
            ApplyMatrix(shear_matrix, plane, about_point=origin),
            ApplyMatrix(shear_matrix, square, about_point=origin),
            ApplyMatrix(shear_matrix, vec_i, about_point=origin),
            ApplyMatrix(shear_matrix, vec_j, about_point=origin),
            ApplyMatrix(shear_matrix, vec_v, about_point=origin),
            Transform(label_i, label_Ti),
            Transform(label_j, label_Tj),
            Transform(label_v, label_Tv),
            run_time=4.0,
            rate_func=smooth
        )
        self.wait(4.5)
        self.play(FadeOut(shear_announcement), run_time=0.8)

        # -------------------------------------------------------------
        # STEP-BY-STEP MATRIX MULTIPLICATION ON LEFT HUD
        # -------------------------------------------------------------
        # Fade out initial column details to make spacious room for step-by-step arithmetic
        self.play(FadeOut(col_header), FadeOut(cols_group), run_time=1.2)

        calc_title = Text("Computing A · v for v = (2, 1)ᵀ:", font="sans-serif", weight=BOLD, color=COLOR_RESULTANT).scale(0.39)
        calc_title.next_to(matrix_labeled, DOWN, buff=0.14, aligned_edge=LEFT).shift(RIGHT * 0.1).set_z_index(21)

        step1 = MathTex(
            r"A\mathbf{v} = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 2 \\ 1 \end{bmatrix}",
            color=COLOR_TEXT
        ).scale(0.68).next_to(calc_title, DOWN, buff=0.10, aligned_edge=LEFT).set_z_index(21)

        step2 = MathTex(
            r"= \begin{bmatrix} 1(2) + 1(1) \\ 0(2) + 1(1) \end{bmatrix}",
            color=COLOR_TEXT_MUTED
        ).scale(0.68).next_to(step1, DOWN, buff=0.10, aligned_edge=LEFT).set_z_index(21)

        step3 = MathTex(
            r"= \begin{bmatrix} 2 + 1 \\ 0 + 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 1 \end{bmatrix}",
            color=COLOR_RESULTANT
        ).scale(0.72).next_to(step2, DOWN, buff=0.10, aligned_edge=LEFT).set_z_index(21)

        step3_box = SurroundingRectangle(step3, color=COLOR_RESULTANT, buff=0.05, stroke_width=1.5).set_z_index(22)

        self.play(FadeIn(calc_title), run_time=1.0)
        self.play(FadeIn(step1, shift=DOWN * 0.15), run_time=1.5)
        self.wait(3.5)
        self.play(FadeIn(step2, shift=DOWN * 0.15), run_time=1.5)
        self.wait(3.5)
        self.play(FadeIn(step3, shift=DOWN * 0.15), Create(step3_box), run_time=1.8)
        self.wait(4.5)

        # -------------------------------------------------------------
        # GEOMETRIC VERIFICATION: 2 * T(i) + 1 * T(j)
        # -------------------------------------------------------------
        geo_verify_text = MathTex(
            r"2\,T(\hat{\mathbf{i}}) + 1\,T(\hat{\mathbf{j}}) = 2\begin{bmatrix} 1 \\ 0 \end{bmatrix} + \begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 1 \end{bmatrix}",
            color=COLOR_I_HAT
        ).scale(0.55).next_to(step3_box, DOWN, buff=0.14, aligned_edge=LEFT).set_z_index(21)

        self.play(FadeIn(geo_verify_text), run_time=1.5)
        self.wait(3.0)

        # Animate geometric verification path on right side:
        # 2 * T(i) is (2, 0)
        # Attach T(j) = (1, 1) starting from (2, 0) to reach (3, 1)
        pt_20 = plane.c2p(2, 0)
        pt_31 = plane.c2p(3, 1)

        vec_2i_transformed = Arrow(origin, pt_20, buff=0, color=COLOR_I_HAT, stroke_width=4.5).set_z_index(8)
        vec_j_attached = Arrow(pt_20, pt_31, buff=0, color=COLOR_J_HAT, stroke_width=4.5).set_z_index(8)

        label_attach = MathTex(r"+ 1\,T(\hat{\mathbf{j}})", color=COLOR_J_HAT).scale(0.64).next_to(vec_j_attached.get_center(), RIGHT, buff=0.1).set_z_index(10)
        label_attach.add_background_rectangle(color=COLOR_BG, opacity=0.85, buff=0.05)

        self.play(GrowArrow(vec_2i_transformed), run_time=1.8)
        self.wait(2.0)
        self.play(GrowArrow(vec_j_attached), FadeIn(label_attach), run_time=1.8)
        self.wait(3.5)

        # Flash Resultant Match - place label above the right plane to prevent overlap or clipping
        match_circle = Circle(radius=0.25, color=COLOR_RESULTANT, stroke_width=3).move_to(pt_31).set_z_index(12)
        match_text = Text("Perfect Match: (3, 1)!", font="sans-serif", weight=BOLD, color=COLOR_RESULTANT).scale(0.42)
        match_text.next_to(plane, UP, buff=0.15).set_z_index(12)

        self.play(Create(match_circle), FadeIn(match_text), run_time=1.2)
        self.wait(7.0)

        # -------------------------------------------------------------
        # TRANSITION TO FULL-SCREEN SUMMARY: HORIZONTAL SHEAR
        # -------------------------------------------------------------
        summary_box = RoundedRectangle(
            corner_radius=0.18,
            width=11.5,
            height=3.4,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.98,
            stroke_color=COLOR_SHAPE,
            stroke_width=2.0
        ).move_to(ORIGIN).set_z_index(35)

        summary_title = Text("Transformation Classification: Horizontal Shear", font="sans-serif", weight=BOLD, color=COLOR_SHAPE).scale(0.54)
        summary_title.next_to(summary_box.get_top(), DOWN, buff=0.28)

        summary_bullets = VGroup(
            Text("• The first basis vector remains unchanged: T(1, 0) = (1, 0).", font="sans-serif", color=COLOR_I_HAT).scale(0.43),
            Text("• The second basis vector moves to (1, 1): T(0, 1) = (1, 1).", font="sans-serif", color=COLOR_J_HAT).scale(0.43),
            Text("• Transformation formula: T(x, y) = (x + y, y).", font="sans-serif", color=COLOR_RESULTANT).scale(0.43),
            Text("• The y-coordinate remains unchanged.", font="sans-serif", color=COLOR_TEXT).scale(0.43),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).next_to(summary_title, DOWN, buff=0.26)

        summary_group = VGroup(summary_box, summary_title, summary_bullets).set_z_index(35)

        self.play(
            FadeOut(VGroup(left_box, left_title, matrix_labeled, calc_title, step1, step2, step3, step3_box, geo_verify_text)),
            FadeOut(VGroup(plane, square, vec_i, label_i, vec_j, label_j, vec_v, label_v, vec_2i_transformed, vec_j_attached, label_attach, match_circle, match_text)),
            FadeIn(summary_group, scale=0.92),
            run_time=2.0
        )
        self.wait(13.1)

        # Fade out Scene
        self.play(
            FadeOut(banner_box),
            FadeOut(banner_group),
            FadeOut(summary_group),
            run_time=1.5
        )
