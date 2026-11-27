"""
Scene 2: ConceptScene
Duration: ~40 seconds
Objective: Formally introduce T: R² → R² and visually demonstrate the two defining
properties of a linear transformation:
1. Additivity: T(u + v) = T(u) + T(v)
2. Homogeneity: T(cv) = cT(v)
Both properties are demonstrated using the same horizontal shear transformation matrix.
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


class ConceptScene(Scene):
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

        banner_title = Text("Concept: Linear Transformation", font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.45)
        banner_sub = MathTex(r"T: \mathbb{R}^2 \to \mathbb{R}^2", color=COLOR_SHAPE).scale(0.8)
        banner_group = VGroup(banner_title, banner_sub).arrange(RIGHT, buff=0.35).move_to(banner_box.get_center()).set_z_index(21)

        self.play(FadeIn(banner_box), FadeIn(banner_group), run_time=1.2)

        # 2. Base Coordinate Plane
        plane = create_custom_plane(
            x_range=(-7, 7, 1),
            y_range=(-4, 4, 1),
            x_length=14,
            y_length=8
        ).set_z_index(0)
        self.play(Create(plane), run_time=1.5)

        # -------------------------------------------------------------
        # PART 1: ADDITIVITY: T(u + v) = T(u) + T(v)
        # -------------------------------------------------------------
        hud_box1 = RoundedRectangle(
            corner_radius=0.15,
            width=5.2,
            height=2.8,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.96,
            stroke_color=COLOR_CARD_BORDER,
            stroke_width=1.5
        ).to_corner(UL, buff=0.4).shift(DOWN * 0.65).set_z_index(20)

        hud_title1 = Text("Property 1: Additivity", font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.40)
        hud_title1.next_to(hud_box1.get_top(), DOWN, buff=0.22)

        formula1 = MathTex(r"T(\mathbf{u} + \mathbf{v}) = T(\mathbf{u}) + T(\mathbf{v})", color=COLOR_TEXT).scale(0.75)
        formula1.next_to(hud_title1, DOWN, buff=0.22)

        eq_defs = MathTex(
            r"\mathbf{u} = \begin{bmatrix} 1 \\ 1 \end{bmatrix},\quad "
            r"\mathbf{v} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}",
            color=COLOR_TEXT_MUTED
        ).scale(0.65)
        eq_defs.next_to(formula1, DOWN, buff=0.2)

        verified_text1 = Text("Vector triangle remains closed!", font="sans-serif", weight=SEMIBOLD, color=COLOR_I_HAT).scale(0.38)
        verified_text1.next_to(eq_defs, DOWN, buff=0.2).set_z_index(21)

        hud_card1 = VGroup(hud_box1, hud_title1, formula1, eq_defs).set_z_index(20)
        self.play(FadeIn(hud_card1, shift=RIGHT * 0.3), run_time=1.2)

        # Vectors for additivity:
        # u = (1, 1), v = (1, 0) placed tip-to-tail from (1, 1) to (2, 1)
        # Resultant u + v = (2, 1)
        vec_u = Arrow(ORIGIN, [1, 1, 0], buff=0, color=COLOR_SHAPE, stroke_width=4.5).set_z_index(5)
        label_u = MathTex(r"\mathbf{u}", color=COLOR_SHAPE).scale(0.7).next_to(vec_u.get_center(), UL, buff=0.1).set_z_index(10)
        label_u.add_background_rectangle(color=COLOR_BG, opacity=0.8, buff=0.06)

        vec_v_tail = Arrow([1, 1, 0], [2, 1, 0], buff=0, color=COLOR_J_HAT, stroke_width=4.5).set_z_index(5)
        label_v = MathTex(r"\mathbf{v}", color=COLOR_J_HAT).scale(0.7).next_to(vec_v_tail.get_center(), UP, buff=0.1).set_z_index(10)
        label_v.add_background_rectangle(color=COLOR_BG, opacity=0.8, buff=0.06)

        vec_sum = Arrow(ORIGIN, [2, 1, 0], buff=0, color=COLOR_RESULTANT, stroke_width=5).set_z_index(5)
        label_sum = MathTex(r"\mathbf{u} + \mathbf{v}", color=COLOR_RESULTANT).scale(0.7).next_to(vec_sum.get_end(), RIGHT, buff=0.15).set_z_index(10)
        label_sum.add_background_rectangle(color=COLOR_BG, opacity=0.8, buff=0.06)

        self.play(GrowArrow(vec_u), FadeIn(label_u), run_time=1.2)
        self.play(GrowArrow(vec_v_tail), FadeIn(label_v), run_time=1.2)
        self.play(GrowArrow(vec_sum), FadeIn(label_sum), run_time=1.4)
        self.wait(2.0)

        # Apply shear transformation [[1, 1], [0, 1]]
        # u(1,1) -> (2,1)
        # v(1,0) [tip-to-tail: from (1,1) to (2,1)] -> from (2,1) to (3,1)
        # sum(2,1) -> (3,1)
        shear_matrix = [[1, 1], [0, 1]]

        label_Tu = MathTex(r"T(\mathbf{u})", color=COLOR_SHAPE).scale(0.7).next_to([1.0, 0.5, 0], UL, buff=0.1).set_z_index(10)
        label_Tu.add_background_rectangle(color=COLOR_BG, opacity=0.8, buff=0.06)

        label_Tv = MathTex(r"T(\mathbf{v})", color=COLOR_J_HAT).scale(0.7).next_to([2.5, 1.0, 0], UP, buff=0.1).set_z_index(10)
        label_Tv.add_background_rectangle(color=COLOR_BG, opacity=0.8, buff=0.06)

        label_Tsum = MathTex(r"T(\mathbf{u}+\mathbf{v})", color=COLOR_RESULTANT).scale(0.7).next_to([3.0, 1.0, 0], RIGHT, buff=0.15).set_z_index(10)
        label_Tsum.add_background_rectangle(color=COLOR_BG, opacity=0.8, buff=0.06)

        self.play(
            ApplyMatrix(shear_matrix, plane),
            ApplyMatrix(shear_matrix, vec_u),
            ApplyMatrix(shear_matrix, vec_v_tail),
            ApplyMatrix(shear_matrix, vec_sum),
            Transform(label_u, label_Tu),
            Transform(label_v, label_Tv),
            Transform(label_sum, label_Tsum),
            run_time=3.5,
            rate_func=smooth
        )
        verified_text1.set_z_index(21)
        self.play(FadeIn(verified_text1), run_time=0.8)
        self.wait(3.0)

        # Clean up Part 1
        self.play(
            FadeOut(hud_card1),
            FadeOut(verified_text1),
            FadeOut(VGroup(vec_u, label_u, vec_v_tail, label_v, vec_sum, label_sum)),
            run_time=1.0
        )

        # Reset plane back to standard un-sheared position
        fresh_plane = create_custom_plane(
            x_range=(-7, 7, 1),
            y_range=(-4, 4, 1),
            x_length=14,
            y_length=8
        ).set_z_index(0)
        self.play(Transform(plane, fresh_plane), run_time=1.2)

        # -------------------------------------------------------------
        # PART 2: HOMOGENEITY: T(c v) = c T(v)
        # -------------------------------------------------------------
        hud_box2 = RoundedRectangle(
            corner_radius=0.15,
            width=5.2,
            height=2.8,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.96,
            stroke_color=COLOR_CARD_BORDER,
            stroke_width=1.5
        ).to_corner(UL, buff=0.4).shift(DOWN * 0.65).set_z_index(20)

        hud_title2 = Text("Property 2: Homogeneity (Scaling)", font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.38)
        hud_title2.next_to(hud_box2.get_top(), DOWN, buff=0.22)

        formula2 = MathTex(r"T(c\mathbf{v}) = c\,T(\mathbf{v})", color=COLOR_TEXT).scale(0.75)
        formula2.next_to(hud_title2, DOWN, buff=0.22)

        eq_defs2 = MathTex(
            r"\mathbf{v} = \begin{bmatrix} 1 \\ 1 \end{bmatrix},\quad c = 2 \implies c\mathbf{v} = \begin{bmatrix} 2 \\ 2 \end{bmatrix}",
            color=COLOR_TEXT_MUTED
        ).scale(0.62)
        eq_defs2.next_to(formula2, DOWN, buff=0.2)

        verified_text2 = Text("Scale factor c = 2 is preserved!", font="sans-serif", weight=SEMIBOLD, color=COLOR_I_HAT).scale(0.38)
        verified_text2.next_to(eq_defs2, DOWN, buff=0.2).set_z_index(21)

        hud_card2 = VGroup(hud_box2, hud_title2, formula2, eq_defs2).set_z_index(20)
        self.play(FadeIn(hud_card2, shift=RIGHT * 0.3), run_time=1.2)

        # Vectors for homogeneity:
        # v = (1, 1), 2v = (2, 2)
        vec_v_base = Arrow(ORIGIN, [1, 1, 0], buff=0, color=COLOR_RESULTANT, stroke_width=5).set_z_index(6)
        label_v_base = MathTex(r"\mathbf{v}", color=COLOR_RESULTANT).scale(0.7).next_to(vec_v_base.get_center(), UL, buff=0.1).set_z_index(10)
        label_v_base.add_background_rectangle(color=COLOR_BG, opacity=0.8, buff=0.06)

        vec_v_scaled = Arrow(ORIGIN, [2, 2, 0], buff=0, color=COLOR_SHAPE, stroke_width=3.5).set_z_index(5)
        label_v_scaled = MathTex(r"2\mathbf{v}", color=COLOR_SHAPE).scale(0.7).next_to(vec_v_scaled.get_end(), UR, buff=0.12).set_z_index(10)
        label_v_scaled.add_background_rectangle(color=COLOR_BG, opacity=0.8, buff=0.06)

        self.play(GrowArrow(vec_v_base), FadeIn(label_v_base), run_time=1.2)
        self.play(GrowArrow(vec_v_scaled), FadeIn(label_v_scaled), run_time=1.2)
        self.wait(2.0)

        label_Tv_base = MathTex(r"T(\mathbf{v})", color=COLOR_RESULTANT).scale(0.7).next_to([1.0, 0.5, 0], UL, buff=0.1).set_z_index(10)
        label_Tv_base.add_background_rectangle(color=COLOR_BG, opacity=0.8, buff=0.06)

        label_Tv_scaled = MathTex(r"2\,T(\mathbf{v})", color=COLOR_SHAPE).scale(0.7).next_to([4.0, 2.0, 0], UR, buff=0.12).set_z_index(10)
        label_Tv_scaled.add_background_rectangle(color=COLOR_BG, opacity=0.8, buff=0.06)

        self.play(
            ApplyMatrix(shear_matrix, plane),
            ApplyMatrix(shear_matrix, vec_v_base),
            ApplyMatrix(shear_matrix, vec_v_scaled),
            Transform(label_v_base, label_Tv_base),
            Transform(label_v_scaled, label_Tv_scaled),
            run_time=3.5,
            rate_func=smooth
        )
        self.play(FadeIn(verified_text2), run_time=0.8)
        self.wait(3.0)

        # -------------------------------------------------------------
        # CONCLUSION / TAKEAWAY BANNER
        # -------------------------------------------------------------
        takeaway_box = RoundedRectangle(
            corner_radius=0.12,
            width=12.0,
            height=1.0,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.96,
            stroke_color=COLOR_SHAPE,
            stroke_width=1.5
        ).to_edge(DOWN, buff=0.45).set_z_index(25)

        takeaway_text = Text(
            "The origin remains fixed: T(0) = 0. Straight lines map to straight lines or collapse into points.",
            font="sans-serif", weight=SEMIBOLD, color=COLOR_TEXT
        ).scale(0.37).move_to(takeaway_box.get_center()).set_z_index(26)

        takeaway_group = VGroup(takeaway_box, takeaway_text).set_z_index(30)
        self.play(FadeIn(takeaway_group, shift=UP * 0.3), run_time=1.2)
        self.wait(5.0)

        # Fade out scene
        self.play(
            FadeOut(banner_box),
            FadeOut(banner_group),
            FadeOut(hud_card2),
            FadeOut(verified_text2),
            FadeOut(takeaway_group),
            FadeOut(VGroup(plane, vec_v_base, label_v_base, vec_v_scaled, label_v_scaled)),
            run_time=1.5
        )
