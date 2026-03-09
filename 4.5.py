from manim import *

class CircleEquationScene(MovingCameraScene):
    def construct(self):
        # 1. Grid Background
        grid = NumberPlane(
            x_range=[-20, 20, 1], 
            y_range=[-10, 10, 1],
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 2,
                "stroke_opacity": 0.3
            }
        )
        self.add(grid) 
        
        # 2. Circle
        # Opacity changed to 0.8
        circle = Circle(radius=2, color=BLUE, stroke_opacity=0.95)
        circle.move_to(ORIGIN) 
        
        self.play(Create(circle), run_time=1.5)
        self.wait(0.5)
        
        # 3. Camera Move
        self.play(
            self.camera.frame.animate.shift(RIGHT * 2),
            run_time=1.5
        )
        self.wait(0.5)
        
        # 4. Equation Derivation
        
        # Step 1: x^2 + y^2 = R^2
        # Position: Top right relative to new view.
        # Center of view is (2, 0). Top is y=4 (default height 8). Right is x=9 (width 14).
        # Let's put it around (4, 2).
        
        eq1 = MathTex("x^2", "+", "y^2", "=", "R^2", font_size=48)
        eq1.move_to([4, 2, 0])
        
        self.play(Write(eq1))
        self.wait(1)
        
        # Step 2: y^2 = R^2 - x^2
        # Transform eq1 to eq2
        eq2 = MathTex("y^2", "=", "R^2", "-", "x^2", font_size=48)
        eq2.move_to(eq1.get_center())
        
        # Specific transform matching parts
        # x^2 moves to right and becomes -x^2
        # + disappears
        # y^2 stays left
        # = stays
        # R^2 stays right
        
        self.play(TransformMatchingTex(eq1, eq2), run_time=1.5)
        self.wait(1)
        
        # Step 3: y = sqrt(R^2 - x^2)
        eq3 = MathTex("y", "=", r"\sqrt{R^2 - x^2}", font_size=48)
        eq3.move_to(eq2.get_center())
        
        self.play(TransformMatchingTex(eq2, eq3), run_time=1.5)
        self.wait(2)

        # 5. Zoom In
        # Keep eq3 fixed relative to camera using updater
        
        # Store initial relative position and dimension
        initial_height = self.camera.frame.get_height()
        rel_pos = eq3.get_center() - self.camera.frame.get_center()
        initial_eq3_width = eq3.get_width()
        
        def eq3_updater(m):
            scale_factor = self.camera.frame.get_height() / initial_height
            # Update position
            m.move_to(self.camera.frame.get_center() + rel_pos * scale_factor)
            # Update scale (set_width is safe for MathTex)
            m.set_width(initial_eq3_width * scale_factor)
            
        eq3.add_updater(eq3_updater)
        
        # Zoom in
        self.play(
            self.camera.frame.animate.scale(0.4).move_to([2, 1, 0]),
            run_time=2
        )
        eq3.remove_updater(eq3_updater)
        self.wait(2)

        # 6. Equation Repositioning and Column Derivation
        
        # New equation with granular parts for alignment
        # "y", "=", "\sqrt{", "R^2", "-", "x^2", "}"
        # Indices: 0, 1, 2, 3, 4, 5, 6
        # Minus sign is at index 4
        eq4 = MathTex("y", "=", r"\sqrt{", "R^2", "-", "x^2", "}", font_size=48)
        # Scale eq4 to match the current zoomed scale of eq3
        # Current frame scale is 0.4, so eq3 appears normal size in frame
        # But in world coordinates, everything is small.
        # eq3 was scaled by updater. Let's match eq4 scale to eq3.
        eq4.scale(0.4) 
        
        # Determine target position
        # Camera center (2, 1). Frame height 3.2. Top y = 2.6.
        # Minus sign (index 4) should be at x=3 (world), y near 2.6
        # Let's align minus sign to [3, 2.5, 0]
        
        # Temporarily move eq4 to match eq3 to start transform smoothly
        eq4.move_to(eq3.get_center())
        
        # We want to animate eq3 transforming into eq4 at the new position
        # Or transform eq3 to eq4 first, then move.
        # Let's just Transform eq3 to eq4 at the target position.
        
        # Position eq4 correctly
        # We need to position eq4 such that its minus sign is at [3, 1.5, 0] (Lowered by 1 unit from 2.5)
        # We can shift eq4 by (Target - Current_Minus_Pos)
        # But we need to place eq4 first.
        eq4.move_to([3, 2.2, 0]) # Rough placement
        # Precise adjustment
        shift_vec = np.array([3, 2.2, 0]) - eq4[4].get_center()
        eq4.shift(shift_vec)
        
        self.play(TransformMatchingTex(eq3, eq4), run_time=1.5)
        self.wait(1)
        
        # 7. Create Column of Expressions
        # \sqrt{R^2 - 0d^2}, \sqrt{R^2 - 1d^2}, \sqrt{R^2 - 4d^2}, \sqrt{R^2 - 9d^2} ... \sqrt{R^2 - R^2}
        
        row_scale = 0.4 * 0.8 # Slightly smaller than equation
        
        # Define expressions
        t1 = MathTex(r"\sqrt{", "R^2", "-", "0d^2", "}", color=WHITE).scale(row_scale)
        t2 = MathTex(r"\sqrt{", "R^2", "-", "1d^2", "}", color=WHITE).scale(row_scale)
        t3 = MathTex(r"\sqrt{", "R^2", "-", "4d^2", "}", color=WHITE).scale(row_scale)
        t4 = MathTex(r"\sqrt{", "R^2", "-", "9d^2", "}", color=WHITE).scale(row_scale)
        t5 = MathTex(r"\vdots", color=WHITE).scale(row_scale)
        t6 = MathTex(r"\sqrt{", "R^2", "-", "R^2", "}", color=WHITE).scale(row_scale)
        
        # Align t1 below eq4's sqrt part
        # eq4 parts: 2:\sqrt, 3:R^2, 4:-, 5:x^2
        # Align t1 center to eq4[2:].get_center() horizontally?
        # User said "align under sqrt(R^2-x^2)"
        target_x = eq4[2:].get_center()[0]
        start_y = eq4.get_bottom()[1] - 0.2
        
        t1.move_to([target_x, start_y, 0])
        t2.next_to(t1, DOWN, buff=0.1)
        t3.next_to(t2, DOWN, buff=0.1)
        t4.next_to(t3, DOWN, buff=0.1)
        t5.next_to(t4, DOWN, buff=0.1)
        t6.next_to(t5, DOWN, buff=0.1)
        
        left_column = VGroup(t1, t2, t3, t4, t5, t6)
        
        self.play(Write(left_column), run_time=2)
        self.wait(1)
        
        # 8. Copy to Smooth Quarter Circle (Blue)
        # R = 2. Quarter circle in first quadrant.
        quarter_circle = AnnularSector(
            inner_radius=0,
            outer_radius=2, 
            angle=PI/2, 
            start_angle=0, 
            color=BLUE, 
            fill_opacity=0.9,
            stroke_width=0
        )
        quarter_circle.move_to(ORIGIN, aligned_edge=DL) # Ensure center is at origin
            
        self.play(TransformFromCopy(left_column, quarter_circle), run_time=2)
        self.wait(1)
        
        # 9. Create R Column
        # "t1 (sqrt(R^2-0d^2)) moves right 1 unit to become R"
        
        r1 = MathTex("R", color=WHITE).scale(row_scale)
        r1.move_to(t1.get_center() + RIGHT * 1.0)
        
        self.play(TransformFromCopy(t1, r1), run_time=1)
        
        # Copy R column
        r2 = r1.copy().move_to([r1.get_center()[0], t2.get_center()[1], 0])
        r3 = r1.copy().move_to([r1.get_center()[0], t3.get_center()[1], 0])
        r4 = r1.copy().move_to([r1.get_center()[0], t4.get_center()[1], 0])
        r5 = MathTex(r"\vdots", color=WHITE).scale(row_scale).move_to([r1.get_center()[0], t5.get_center()[1], 0])
        r6 = r1.copy().move_to([r1.get_center()[0], t6.get_center()[1], 0])
        
        right_column = VGroup(r1, r2, r3, r4, r5, r6)
        # Animate creation of rest of R column
        self.play(TransformFromCopy(r1, right_column[1:]), run_time=1)
        self.wait(1)
        
        # 10. Copy to Smooth Square (Red)
        # Square is 2x2, from x=0 to 2, y=0 to 2
        square = Square(side_length=2, color=RED, fill_opacity=0.5, stroke_width=0)
        square.move_to([1, 1, 0]) # Center at (1,1)
            
        self.play(TransformFromCopy(right_column, square), run_time=2)
        self.wait(2)

        # 11. Cleanup and Transition
        # Remove all text
        self.play(
            FadeOut(eq4),
            FadeOut(left_column),
            FadeOut(right_column),
            run_time=1
        )

        # Zoom back to original state (showing full circle at origin)
        # Original state was just circle at origin.
        # Current frame is scaled 0.4 and at [2, 1, 0]
        # We want to go back to scale 1 and center [0, 0, 0] or [2, 0, 0]?
        # The user said "return to original initial state". 
        # Initial state was circle at origin. Then camera shifted to [2, 0, 0].
        # Let's go to [2, 0, 0] scale 1 to see everything clearly including the upcoming square at x=6?
        # If we go to ORIGIN, x=6 will be far right.
        # Let's assume "original initial state" implies the state before zooming in.
        # Before zooming in, camera was at [2, 0, 0] (shifted RIGHT * 2).
        self.play(
            self.camera.frame.animate.scale(2.5).move_to([2, 0, 0]),
            run_time=2
        )

        # 12. Fill Geometries
        # Fill entire circle (Radius 2)
        full_circle = Circle(radius=2, color=BLUE, fill_opacity=0.5, stroke_width=0).move_to(ORIGIN)
        # Transform the quarter circle and the original stroke circle into full filled circle
        self.play(
            ReplacementTransform(quarter_circle, full_circle),
            circle.animate.set_stroke(opacity=0), # Hide original stroke
            run_time=1.5
        )
        self.add(full_circle) # Ensure it's added

        # Fill entire circumscribed square (Side 4)
        full_square = Square(side_length=4, color=RED, fill_opacity=0.5, stroke_width=0).move_to(ORIGIN)
        # Transform the small square into full square
        self.play(
            ReplacementTransform(square, full_square),
            run_time=1.5
        )

        # 13. Move Square
        # Move center to (6, 0)
        self.play(full_square.animate.move_to([6, 0, 0]), run_time=2)
        self.wait(0.5)

        # 14. Hide Grid/Axes and Rotate/Scale
        self.play(FadeOut(grid), run_time=1)

        # Group circle and square
        shape_group = VGroup(full_circle, full_square)
        
        # Rotate 90 deg clockwise (-90) around (3, 0)
        # Scale 3/4 around (3, 0)
        self.play(
            shape_group.animate.rotate(-90*DEGREES, about_point=[3, 0, 0])
                               .scale(0.75, about_point=[3, 0, 0]),
            run_time=2
        )
        self.wait(1)

        # 15. Final Layout
        # Shift left by 3 units (centering x=3 -> x=0)
        self.play(shape_group.animate.shift(LEFT * 3), run_time=1.5)

        # Insert fraction line
        # Length 4. Center at ORIGIN (since shapes are at x=0, y=2.25 and y=-2.25)
        fraction_line = Line(start=[-2, 0, 0], end=[2, 0, 0], color=WHITE, stroke_width=4)
        
        self.play(Create(fraction_line), run_time=1)
        
        # Add = \pi/4
        # Align to the right of the fraction line
        result_tex = MathTex("=", r"\frac{\pi}{4}", font_size=72).scale(3)
        result_tex.next_to(fraction_line, RIGHT, buff=0.5)
        
        self.play(Write(result_tex), run_time=1.5)
        self.wait(3)

        # 16. Transform to Square
        # Normal size (no scale(3))
        final_tex = MathTex("=", r"\square", font_size=72) 
        final_tex.next_to(fraction_line, RIGHT, buff=0.5)
        
        self.play(Transform(result_tex, final_tex), run_time=1.5)
        self.wait(2)

