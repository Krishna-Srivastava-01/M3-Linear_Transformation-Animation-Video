"""
Scene 1: HookScene
Duration: ~35 seconds
Objective: Hook the viewer by presenting a static grid with vectors and a shape,
applying an active 2x2 shear transformation, and unveiling the project title,
subtitle, and student metadata for the M3 internal assessment.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from manim import *
from config import (
    COLOR_BG, COLOR_TEXT, COLOR_TEXT_MUTED, COLOR_I_HAT,
    COLOR_J_HAT, COLOR_RESULTANT, COLOR_GRID, COLOR_SHAPE,
    COLOR_CARD_BG, COLOR_CARD_BORDER, STUDENT_NAME,
    STUDENT_ID, COURSE_NAME, PROJECT_TITLE, PROJECT_SUBTITLE,
    create_custom_plane
)


class HookScene(Scene):
    def construct(self):
        # 1. Background plane setup
        plane = create_custom_plane(
            x_range=(-8, 8, 1),
            y_range=(-5, 5, 1),
            x_length=16,
            y_length=10
        )

        # 2. Highlighted unit square at [0, 1] x [0, 1]
        square = Polygon(
            ORIGIN, RIGHT, RIGHT + UP, UP,
            stroke_color=COLOR_SHAPE,
            stroke_width=3,
            fill_color=COLOR_SHAPE,
            fill_opacity=0.3
        )

        # 3. Key geometric vectors
        vec_i = Vector(RIGHT, color=COLOR_I_HAT, stroke_width=4.5)
        vec_j = Vector(UP, color=COLOR_J_HAT, stroke_width=4.5)
        vec_v1 = Vector([2, 1, 0], color=COLOR_RESULTANT, stroke_width=4.5)
        vec_v2 = Vector([-2.5, 0.8, 0], color=COLOR_TEXT_MUTED, stroke_width=3.5)
        vec_v3 = Vector([-1.8, -1.8, 0], color=COLOR_SHAPE, stroke_width=3.5)

        vectors = VGroup(vec_i, vec_j, vec_v1, vec_v2, vec_v3)

        # Build initial scene elements
        self.play(Create(plane), run_time=2.0)
        self.play(
            FadeIn(square, scale=0.8),
            LaggedStart(
                GrowArrow(vec_i),
                GrowArrow(vec_j),
                GrowArrow(vec_v1),
                GrowArrow(vec_v2),
                GrowArrow(vec_v3),
                lag_ratio=0.2
            ),
            run_time=2.5
        )
        self.wait(1.5)

        # 4. Floating HUD card displaying the transformation matrix A
        hud_box = RoundedRectangle(
            corner_radius=0.15,
            width=5.2,
            height=2.2,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.92,
            stroke_color=COLOR_CARD_BORDER,
            stroke_width=1.5
        ).to_corner(UL, buff=0.45)

        hud_title = Text("Transformation Matrix", font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.38)
        hud_title.next_to(hud_box.get_top(), DOWN, buff=0.18)

        matrix_tex = MathTex(
            r"A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}",
            color=COLOR_TEXT
        ).scale(0.9)
        matrix_tex.next_to(hud_title, DOWN, buff=0.15)

        matrix_hud = VGroup(hud_box, hud_title, matrix_tex)

        self.play(
            FadeIn(matrix_hud, shift=DOWN * 0.4),
            run_time=1.5
        )
        self.wait(2.5)

        # 5. Smoothly apply the shear transformation to the entire space
        shear_matrix = [[1, 1], [0, 1]]
        transformable_group = VGroup(plane, square, vectors)

        transform_label = Text("Applying Horizontal Shear...", font="sans-serif", color=COLOR_RESULTANT).scale(0.4)
        transform_label.next_to(matrix_hud, DOWN, buff=0.25, aligned_edge=LEFT)

        self.play(FadeIn(transform_label), run_time=0.8)
        self.play(
            ApplyMatrix(shear_matrix, transformable_group),
            run_time=4.0,
            rate_func=smooth
        )
        self.wait(2.5)
        self.play(FadeOut(transform_label), FadeOut(matrix_hud), run_time=1.0)

        # 6. Smooth transition to title sequence
        # Dim transformed grid and vectors to focus attention on title card
        self.play(
            transformable_group.animate.set_opacity(0.18),
            run_time=1.8
        )

        # 7. Opening Title Sequence and Student Metadata
        title_box = RoundedRectangle(
            corner_radius=0.25,
            width=11.2,
            height=4.6,
            fill_color=COLOR_CARD_BG,
            fill_opacity=0.95,
            stroke_color=COLOR_CARD_BORDER,
            stroke_width=2.0
        ).move_to(ORIGIN)

        title = Text(PROJECT_TITLE, font="sans-serif", weight=BOLD, color=COLOR_TEXT).scale(0.85)
        title.move_to(title_box.get_top() + DOWN * 0.9)

        subtitle = Text(PROJECT_SUBTITLE, font="sans-serif", color=COLOR_SHAPE).scale(0.55)
        subtitle.next_to(title, DOWN, buff=0.3)

        divider = Line(LEFT * 4.5, RIGHT * 4.5, stroke_color=COLOR_GRID, stroke_width=1.5)
        divider.next_to(subtitle, DOWN, buff=0.35)

        student_info = VGroup(
            Text(f"Student: {STUDENT_NAME}", font="sans-serif", weight=SEMIBOLD, color=COLOR_TEXT).scale(0.42),
            Text(f"URN: {STUDENT_ID}", font="sans-serif", color=COLOR_TEXT_MUTED).scale(0.40),
            Text(f"Course: {COURSE_NAME}", font="sans-serif", color=COLOR_RESULTANT).scale(0.40),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        student_info.next_to(divider, DOWN, buff=0.35)

        full_title_group = VGroup(title_box, title, subtitle, divider, student_info)

        self.play(
            FadeIn(title_box, scale=0.92),
            Write(title),
            run_time=2.2
        )
        self.play(
            FadeIn(subtitle, shift=UP * 0.2),
            Create(divider),
            LaggedStart(
                *[FadeIn(item, shift=RIGHT * 0.3) for item in student_info],
                lag_ratio=0.25
            ),
            run_time=2.2
        )

        # Hold for narration
        self.wait(8.5)

        # Fade out before next scene
        self.play(FadeOut(full_title_group), FadeOut(transformable_group), run_time=1.5)
