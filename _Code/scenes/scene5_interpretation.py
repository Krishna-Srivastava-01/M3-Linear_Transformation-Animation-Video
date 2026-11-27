"""
Scene 5: InterpretationScene
Duration: ~55 seconds
Objective: Demonstrate three distinct linear transformations, resetting the grid between each:
1. Horizontal stretching: [[2, 0], [0, 1]]
2. 90-degree counterclockwise rotation: [[0, -1], [1, 0]]
3. Horizontal shear: [[1, 1], [0, 1]]
Highlight the two universal invariants:
- Origin stays fixed: T(0) = 0
- Grid lines remain straight and parallel
Briefly connect to real-world applications in Computer Graphics and Machine Learning.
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


class InterpretationScene(Scene):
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

        banner_title = Text("Interpretation: A Gallery of Transformations", font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.44)
        banner_sub = Text("How different matrices reshape space", font="sans-serif", color=COLOR_SHAPE).scale(0.40)
        banner_group = VGroup(banner_title, banner_sub).arrange(RIGHT, buff=0.4).move_to(banner_box.get_center()).set_z_index(26)

        self.play(FadeIn(banner_box), FadeIn(banner_group), run_time=1.2)

        # 2. Base Coordinate Plane
        plane = create_custom_plane(
            x_range=(-6, 6, 1),
            y_range=(-3, 3, 1),
            x_length=12,
            y_length=6
        ).set_z_index(0)

        origin = plane.c2p(0, 0)
        self.play(Create(plane), run_time=1.5)

        # -------------------------------------------------------------
        # TRANSFORMATION 1: HORIZONTAL STRETCH [[2, 0], [0, 1]]
        # -------------------------------------------------------------
        hud_box = RoundedRectangle(
            corner_radius=0.15,
            width=5.8,
            height=2.25,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.96,
            stroke_color=COLOR_CARD_BORDER,
            stroke_width=1.5
        ).to_corner(UL, buff=0.4).shift(DOWN * 0.95).set_z_index(20)

        t1_title = Text("1. Horizontal Stretch", font="sans-serif", weight=BOLD, color=COLOR_SHAPE).scale(0.46)
        t1_title.next_to(hud_box.get_top(), DOWN, buff=0.20)

        t1_mat = MathTex(
            r"A_1 = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix},\quad "
            r"\hat{\mathbf{i}} \to \begin{bmatrix} 2 \\ 0 \end{bmatrix},\; "
            r"\hat{\mathbf{j}} \to \begin{bmatrix} 0 \\ 1 \end{bmatrix}",
            color=COLOR_TEXT
        ).scale(0.72)
        t1_mat.next_to(t1_title, DOWN, buff=0.18)

        t1_hud = VGroup(hud_box, t1_title, t1_mat).set_z_index(20)

        # Geometry for T1
        sq1 = Polygon(
            origin, plane.c2p(1, 0), plane.c2p(1, 1), plane.c2p(0, 1),
            stroke_color=COLOR_SHAPE, stroke_width=2.5,
            fill_color=COLOR_SHAPE, fill_opacity=0.3
        ).set_z_index(2)

        vec_i1 = Arrow(origin, plane.c2p(1, 0), buff=0, color=COLOR_I_HAT, stroke_width=5).set_z_index(5)
        vec_j1 = Arrow(origin, plane.c2p(0, 1), buff=0, color=COLOR_J_HAT, stroke_width=5).set_z_index(5)

        t1_geom = VGroup(plane, sq1, vec_i1, vec_j1)

        self.play(FadeIn(t1_hud), FadeIn(sq1), GrowArrow(vec_i1), GrowArrow(vec_j1), run_time=1.2)
        self.wait(1.5)

        # Apply Matrix 1: Horizontal Stretch
        mat1 = [[2, 0], [0, 1]]
        self.play(ApplyMatrix(mat1, t1_geom), run_time=3.0, rate_func=smooth)
        self.wait(4.5)

        # Reset Grid 1
        fresh_plane1 = create_custom_plane(x_range=(-6, 6, 1), y_range=(-3, 3, 1), x_length=12, y_length=6).set_z_index(0)
        self.play(
            FadeOut(t1_hud),
            FadeOut(sq1), FadeOut(vec_i1), FadeOut(vec_j1),
            Transform(plane, fresh_plane1),
            run_time=1.2
        )

        # -------------------------------------------------------------
        # TRANSFORMATION 2: 90° CCW ROTATION [[0, -1], [1, 0]]
        # -------------------------------------------------------------
        t2_title = Text("2. 90° CCW Rotation", font="sans-serif", weight=BOLD, color=COLOR_RESULTANT).scale(0.46)
        t2_title.next_to(hud_box.get_top(), DOWN, buff=0.20)

        t2_mat = MathTex(
            r"A_2 = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix},\quad "
            r"\hat{\mathbf{i}} \to \begin{bmatrix} 0 \\ 1 \end{bmatrix},\; "
            r"\hat{\mathbf{j}} \to \begin{bmatrix} -1 \\ 0 \end{bmatrix}",
            color=COLOR_TEXT
        ).scale(0.72)
        t2_mat.next_to(t2_title, DOWN, buff=0.18)

        t2_hud = VGroup(hud_box, t2_title, t2_mat).set_z_index(20)

        sq2 = Polygon(
            origin, plane.c2p(1, 0), plane.c2p(1, 1), plane.c2p(0, 1),
            stroke_color=COLOR_RESULTANT, stroke_width=2.5,
            fill_color=COLOR_RESULTANT, fill_opacity=0.3
        ).set_z_index(2)

        vec_i2 = Arrow(origin, plane.c2p(1, 0), buff=0, color=COLOR_I_HAT, stroke_width=5).set_z_index(5)
        vec_j2 = Arrow(origin, plane.c2p(0, 1), buff=0, color=COLOR_J_HAT, stroke_width=5).set_z_index(5)

        t2_geom = VGroup(plane, sq2, vec_i2, vec_j2)

        self.play(FadeIn(t2_hud), FadeIn(sq2), GrowArrow(vec_i2), GrowArrow(vec_j2), run_time=1.2)
        self.wait(1.5)

        # Apply Matrix 2: 90° Rotation
        mat2 = [[0, -1], [1, 0]]
        self.play(ApplyMatrix(mat2, t2_geom), run_time=3.0, rate_func=smooth)
        self.wait(4.5)

        # Reset Grid 2
        fresh_plane2 = create_custom_plane(x_range=(-6, 6, 1), y_range=(-3, 3, 1), x_length=12, y_length=6).set_z_index(0)
        self.play(
            FadeOut(t2_hud),
            FadeOut(sq2), FadeOut(vec_i2), FadeOut(vec_j2),
            Transform(plane, fresh_plane2),
            run_time=1.2
        )

        # -------------------------------------------------------------
        # TRANSFORMATION 3: HORIZONTAL SHEAR [[1, 1], [0, 1]]
        # -------------------------------------------------------------
        t3_title = Text("3. Horizontal Shear", font="sans-serif", weight=BOLD, color=COLOR_I_HAT).scale(0.46)
        t3_title.next_to(hud_box.get_top(), DOWN, buff=0.20)

        t3_mat = MathTex(
            r"A_3 = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix},\quad "
            r"\hat{\mathbf{i}} \to \begin{bmatrix} 1 \\ 0 \end{bmatrix},\; "
            r"\hat{\mathbf{j}} \to \begin{bmatrix} 1 \\ 1 \end{bmatrix}",
            color=COLOR_TEXT
        ).scale(0.72)
        t3_mat.next_to(t3_title, DOWN, buff=0.18)

        t3_hud = VGroup(hud_box, t3_title, t3_mat).set_z_index(20)

        sq3 = Polygon(
            origin, plane.c2p(1, 0), plane.c2p(1, 1), plane.c2p(0, 1),
            stroke_color=COLOR_I_HAT, stroke_width=2.5,
            fill_color=COLOR_I_HAT, fill_opacity=0.3
        ).set_z_index(2)

        vec_i3 = Arrow(origin, plane.c2p(1, 0), buff=0, color=COLOR_I_HAT, stroke_width=5).set_z_index(5)
        vec_j3 = Arrow(origin, plane.c2p(0, 1), buff=0, color=COLOR_J_HAT, stroke_width=5).set_z_index(5)

        t3_geom = VGroup(plane, sq3, vec_i3, vec_j3)

        self.play(FadeIn(t3_hud), FadeIn(sq3), GrowArrow(vec_i3), GrowArrow(vec_j3), run_time=1.2)
        self.wait(1.5)

        # Apply Matrix 3: Shear
        mat3 = [[1, 1], [0, 1]]
        self.play(ApplyMatrix(mat3, t3_geom), run_time=3.0, rate_func=smooth)
        self.wait(4.0)

        # -------------------------------------------------------------
        # INVARIANTS & APPLICATIONS DUAL-CARD PRESENTATION
        # -------------------------------------------------------------
        # Dim sheared plane in background
        self.play(
            FadeOut(t3_hud),
            FadeOut(sq3), FadeOut(vec_i3), FadeOut(vec_j3),
            plane.animate.set_opacity(0.12),
            run_time=1.5
        )

        # Card 1: Geometric Properties (Left)
        inv_box = RoundedRectangle(
            corner_radius=0.18,
            width=6.0,
            height=4.4,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.97,
            stroke_color=COLOR_SHAPE,
            stroke_width=2.0
        ).shift(LEFT * 3.25 + DOWN * 0.25).set_z_index(30)

        inv_title = Text("Key Geometric Properties", font="sans-serif", weight=BOLD, color=COLOR_SHAPE).scale(0.48)
        inv_title.next_to(inv_box.get_top(), DOWN, buff=0.25)

        inv_bullets = VGroup(
            Text("1. Origin Remains Fixed:", font="sans-serif", weight=SEMIBOLD, color=COLOR_TEXT).scale(0.41),
            MathTex(r"T(\mathbf{0}) = \mathbf{0}", color=COLOR_RESULTANT).scale(0.78),
            Text("2. Lines Stay Straight or Collapse:", font="sans-serif", weight=SEMIBOLD, color=COLOR_TEXT).scale(0.41),
            Text("Straight lines map to straight lines or points.", font="sans-serif", color=COLOR_TEXT_MUTED).scale(0.35),
            Text("3. Invertible Maps (Shown Here):", font="sans-serif", weight=SEMIBOLD, color=COLOR_TEXT).scale(0.41),
            Text("Parallel lines remain parallel.", font="sans-serif", color=COLOR_TEXT_MUTED).scale(0.35),
        ).arrange(DOWN, buff=0.14, aligned_edge=LEFT).next_to(inv_title, DOWN, buff=0.22)

        inv_group = VGroup(inv_box, inv_title, inv_bullets).set_z_index(30)

        # Card 2: Real-World Applications (Right)
        app_box = RoundedRectangle(
            corner_radius=0.18,
            width=6.0,
            height=4.4,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.97,
            stroke_color=COLOR_I_HAT,
            stroke_width=2.0
        ).shift(RIGHT * 3.25 + DOWN * 0.25).set_z_index(30)

        app_title = Text("Real-World Applications", font="sans-serif", weight=BOLD, color=COLOR_I_HAT).scale(0.48)
        app_title.next_to(app_box.get_top(), DOWN, buff=0.25)

        app_bullets = VGroup(
            Text("• Computer Graphics & Gaming:", font="sans-serif", weight=SEMIBOLD, color=COLOR_TEXT).scale(0.41),
            Text("3D mesh rotations, scaling characters,", font="sans-serif", color=COLOR_TEXT_MUTED).scale(0.35),
            Text("and camera projections.", font="sans-serif", color=COLOR_TEXT_MUTED).scale(0.35),
            Text("• Machine Learning & AI:", font="sans-serif", weight=SEMIBOLD, color=COLOR_TEXT).scale(0.41),
            Text("Linear transformations transform feature", font="sans-serif", color=COLOR_TEXT_MUTED).scale(0.35),
            Text("vectors in machine learning models:", font="sans-serif", color=COLOR_TEXT_MUTED).scale(0.35),
            MathTex(r"\mathbf{z} = W\mathbf{x}", color=COLOR_RESULTANT).scale(0.80),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(app_title, DOWN, buff=0.20)

        app_group = VGroup(app_box, app_title, app_bullets).set_z_index(30)

        self.play(
            FadeIn(inv_group, shift=RIGHT * 0.3),
            FadeIn(app_group, shift=LEFT * 0.3),
            run_time=2.0
        )
        self.wait(14.8)

        # Fade out Scene
        self.play(
            FadeOut(banner_box),
            FadeOut(banner_group),
            FadeOut(inv_group),
            FadeOut(app_group),
            FadeOut(plane),
            run_time=1.5
        )
