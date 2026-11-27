from manim import *

class TestAnimation(Scene):
    def construct(self):
        plane = NumberPlane()

        matrix = MathTex(
            r"A=\begin{bmatrix}1&1\\0&1\end{bmatrix}"
        ).to_corner(UL)

        matrix.add_background_rectangle()

        self.play(Create(plane))
        self.play(Write(matrix))

        self.play(
            ApplyMatrix(
                [[1, 1], [0, 1]],
                plane
            ),
            run_time=3
        )

        self.wait(2)
