from manim import *

class TriangleAreaProof(Scene):
    def construct(self):
        # Parameters
        d = 4
        h = 3
        x_shift = 1 # The top vertex horizontal offset
        
        # Coordinates
        A = np.array([0., 0., 0.])
        B = np.array([d, 0., 0.])
        C = np.array([x_shift, h, 0.], dtype=float)
        
        # Shift to center the scene roughly
        # The final rectangle will be from x_shift to x_shift + d
        # The whole shape spans from 0 to d + x_shift = 5
        # Center x around 2.5. Center y around 1.5.
        center_shift = np.array([-2.5, -1.5, 0])
        
        A += center_shift
        B += center_shift
        C += center_shift
        
        # 0-2s: Create a triangle
        triangle = Polygon(A, B, C, color=BLUE, fill_opacity=0.5)
        
        # Labels
        # Base d
        brace_d = Brace(Line(A, B), DOWN)
        label_d = brace_d.get_text("d")
        
        # Height h
        # Project C onto AB
        D = np.array([C[0], A[1], 0])
        height_line = DashedLine(C, D, color=YELLOW)
        label_h = MathTex("h").next_to(height_line, RIGHT, buff=0.1)
        
        self.play(Create(triangle), run_time=1)
        self.play(FadeIn(brace_d), FadeIn(label_d), Create(height_line), FadeIn(label_h), run_time=1)
        
        # 2-4s: Copy triangle and complete to quadrilateral (parallelogram)
        # Rotate 180 degrees around midpoint of BC
        midpoint_BC = (B + C) / 2
        triangle_copy = triangle.copy()
        
        # We want to animate the copy appearing and rotating/moving
        self.play(
            Rotate(triangle_copy, angle=PI, about_point=midpoint_BC),
            run_time=2
        )
        
        # Now we have a parallelogram.
        # Vertices of parallelogram: A, B, C', C (where C' is rotated A)
        # Actually, let's verify vertices.
        # Rotated A around M_BC: A' = 2M - A = (B+C) - A
        # A' = (d,0) + (x, h) - (0,0) = (d+x, h) (relative to origin before shift)
        # So parallelogram is A, B, A', C.
        # Let's group them
        parallelogram_group = VGroup(triangle, triangle_copy)
        
        # 4-7s: Cut and paste to form rectangle
        # Cut triangle is the part on the left: A, D, C
        # Vertices: A(0,0), D(x,0), C(x,h) (plus shifts)
        # We need to slice this part from the original triangle?
        # Visually, the original triangle is A-B-C.
        # The cut part is A-D-C. The remaining part is D-B-C.
        # We can just create these shapes on top or replace the triangle.
        
        D_point = D # Already calculated
        
        # Left triangle (to be cut)
        cut_triangle = Polygon(A, D_point, C, color=BLUE, fill_opacity=0.5)
        # Middle trapezoid (remainder of original triangle)
        # D, B, C
        # Wait, triangle is A, B, C.
        # D is on AB.
        # So A-D-C is the left part. D-B-C is the right part.
        remainder_trapezoid = Polygon(D_point, B, C, color=BLUE, fill_opacity=0.5)
        
        # Replace original triangle with these two parts visually (instant swap or fade)
        self.remove(triangle)
        self.add(cut_triangle, remainder_trapezoid)
        # Also remove the height line and label temporarily or move them?
        # The user says "height h moves to rectangle side".
        # The height line is C-D. It is already the side of the cut_triangle.
        # So when cut_triangle moves, the height line moves with it?
        # Or does the height line stay?
        # "Height h moves to one side of the rectangle"
        # The cut_triangle has side CD which is vertical.
        # If we move cut_triangle to the right by d:
        # A -> B
        # D -> D + (d,0)
        # C -> C + (d,0) = A'
        # The side CD moves to (D+d)-(C+d).
        # This will be the RIGHT side of the rectangle.
        # The LEFT side of the rectangle is formed by the vertical line from C to D? 
        # Wait.
        # Original shape: Parallelogram A B A' C.
        # Rectangle target: D (x,0) -> D+d (x+d,0) -> A' (x+d, h) -> C (x,h).
        # We need to fill the gap on the right (B to D+d) using the piece on the left (A to D).
        # Yes, move A-D-C to B-(D+d)-A'.
        
        vector_shift = np.array([d, 0, 0])
        
        # Animate the move
        # We move cut_triangle and the height line/label?
        # The height line is strictly C-D.
        # Let's group height line with cut_triangle so it moves to become the side.
        
        moving_group = VGroup(cut_triangle, height_line, label_h)
        
        self.play(
            moving_group.animate.shift(vector_shift),
            brace_d.animate.shift(np.array([x_shift, 0, 0])),
            label_d.animate.shift(np.array([x_shift, 0, 0])),
            run_time=3
        )
        
        # Now we have a rectangle formed by remainder_trapezoid, triangle_copy, and shifted cut_triangle.
        
        # 7-10s: Display S_square = dh
        # Note: Manim uses LaTeX. S_square can be S_{\square} or just text.
        # "S_□=dh"
        
        # Position the text. Maybe above or below.
        formula1 = MathTex(r"S_{\square}", r"=", r"d", r"h")
        formula1.to_edge(UP)
        self.play(Write(formula1), run_time=3)
        
        # 10-11s: Wait 1s
        self.wait(1)
        
        # 11-13s: Add "= 2S_triangle" with 2 in yellow (2s duration)
        # "dh right side add = 2S_triangle"
        # We can transform formula1 to formula2: S_square = dh = 2 S_triangle
        formula2 = MathTex(r"S_{\square}", r"=", r"d", r"h", r"=", r"2", r"S_{\triangle}")
        formula2.to_edge(UP)
        # Color the '2' yellow.
        formula2.set_color_by_tex("2", YELLOW)
        
        self.play(TransformMatchingTex(formula1, formula2), run_time=2)
        
        # 13-15s: Transform to S_triangle = 1/2 dh (2s duration)
        # S_square disappears.
        # S_triangle moves to left. dh moves to right.
        # 2 becomes 1/2.
        formula3 = MathTex(r"S_{\triangle}", r"=", r"\frac{1}{2}", r"d", r"h")
        formula3.to_edge(UP)
        formula3.set_color_by_tex(r"\frac{1}{2}", YELLOW)
        
        self.play(TransformMatchingTex(formula2, formula3, key_map={"2": r"\frac{1}{2}"}), run_time=2)
        
        self.wait(1)

