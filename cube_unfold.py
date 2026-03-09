from manim import *
import numpy as np

class CubeUnfolding(ThreeDScene):
    def construct(self):
        # Configuration
        side_length = 2.0
        face_color = BLUE
        face_opacity = 0.4
        stroke_color = WHITE
        stroke_width = 2
        
        # Camera Setup
        # Start with a nice 3D angle
        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)
        
        # 1. Create Bottom Face
        # Position: Centered at origin in X,Y. Z is at -side_length/2
        bottom = Square(side_length=side_length)
        bottom.set_fill(face_color, opacity=face_opacity)
        bottom.set_stroke(stroke_color, width=stroke_width)
        # Move to bottom position (z = -1)
        bottom.move_to(OUT * (-side_length / 2))
        
        self.add(bottom)
        self.wait(0.5)
        
        # 2. Cube Formation
        # "Bottom face copies and rises to be the top face"
        top = bottom.copy()
        
        # Create other faces
        # Front: y = -1. Normal -Y. (Rotate 90 RIGHT)
        front = Square(side_length=side_length)
        front.set_fill(face_color, opacity=face_opacity)
        front.set_stroke(stroke_color, width=stroke_width)
        front.rotate(90 * DEGREES, axis=RIGHT)
        front.move_to(DOWN * side_length / 2)
        
        # Back: y = 1. Normal +Y. (Rotate -90 RIGHT)
        back = Square(side_length=side_length)
        back.set_fill(face_color, opacity=face_opacity)
        back.set_stroke(stroke_color, width=stroke_width)
        back.rotate(-90 * DEGREES, axis=RIGHT)
        back.move_to(UP * side_length / 2)
        
        # Right: x = 1. Normal +X. (Rotate 90 UP)
        right = Square(side_length=side_length)
        right.set_fill(face_color, opacity=face_opacity)
        right.set_stroke(stroke_color, width=stroke_width)
        right.rotate(90 * DEGREES, axis=UP)
        right.move_to(RIGHT * side_length / 2)
        
        # Left: x = -1. Normal -X. (Rotate -90 UP)
        left = Square(side_length=side_length)
        left.set_fill(face_color, opacity=face_opacity)
        left.set_stroke(stroke_color, width=stroke_width)
        left.rotate(-90 * DEGREES, axis=UP)
        left.move_to(LEFT * side_length / 2)
        
        sides = VGroup(front, back, left, right)
        
        # Animation: Top moves up, Sides fade in
        self.play(
            top.animate.move_to(OUT * (side_length / 2)),
            FadeIn(sides),
            run_time=0.5
        )
        
        self.wait(0.5)
        
        # 3. Unfolding
        # We use a ValueTracker to control the unfolding angle (0 to 90 degrees)
        unfold_tracker = ValueTracker(0)
        
        # Save initial states
        front.save_state()
        back.save_state()
        left.save_state()
        right.save_state()
        top.save_state()
        
        # Pivots (Shared edges with Bottom)
        pivot_front = np.array([0, -side_length/2, -side_length/2])
        pivot_back = np.array([0, side_length/2, -side_length/2])
        pivot_right = np.array([side_length/2, 0, -side_length/2])
        pivot_left = np.array([-side_length/2, 0, -side_length/2])
        
        # Updaters
        
        # Front: Normal -Y -> +Z. Rotate +90 deg around X.
        def update_front(m):
            m.restore()
            theta = unfold_tracker.get_value() * DEGREES
            m.rotate(theta, axis=RIGHT, about_point=pivot_front)
            
        # Back: Normal +Y -> +Z. Rotate -90 deg around X.
        def update_back(m):
            m.restore()
            theta = -unfold_tracker.get_value() * DEGREES
            m.rotate(theta, axis=RIGHT, about_point=pivot_back)
            
        # Right: Normal +X -> +Z. Rotate -90 deg around Y (axis=UP).
        def update_right(m):
            m.restore()
            theta = unfold_tracker.get_value() * DEGREES
            m.rotate(theta, axis=UP, about_point=pivot_right)
            
        # Left: Normal -X -> +Z. Rotate +90 deg around Y (axis=UP).
        def update_left(m):
            m.restore()
            theta = -unfold_tracker.get_value() * DEGREES
            m.rotate(theta, axis=UP, about_point=pivot_left)
            
        # Top: Attached to Back.
        def update_top(m):
            m.restore()
            val = unfold_tracker.get_value()
            theta_back = -val * DEGREES 
            theta_top = -val * DEGREES 
            
            # 1. Rotate with Back
            m.rotate(theta_back, axis=RIGHT, about_point=pivot_back)
            
            # 2. Rotate relative to Back
            # Calculate new position of the pivot edge (Top-Back edge)
            edge_initial = pivot_back + np.array([0, 0, side_length]) # (0, 1, -1) + (0, 0, 2) = (0, 1, 1)
            
            # Vector from pivot_back
            v = edge_initial - pivot_back # (0, 0, 2)
            
            c = np.cos(theta_back)
            s = np.sin(theta_back)
            
            # Rotate v around X axis
            v_new = np.array([0, -v[2]*s, v[2]*c]) # 0*c - 2*s, 0*s + 2*c
            
            new_edge = pivot_back + v_new
            
            # Rotate m around new_edge
            m.rotate(theta_top, axis=RIGHT, about_point=new_edge)

        front.add_updater(update_front)
        back.add_updater(update_back)
        left.add_updater(update_left)
        right.add_updater(update_right)
        top.add_updater(update_top)
        
        # Play Animation and Move Camera
        self.play(
            unfold_tracker.animate.set_value(90),
            self.camera.phi_tracker.animate.set_value(0),
            self.camera.theta_tracker.animate.set_value(-90 * DEGREES),
            run_time=2,
            rate_func=smooth
        )
        
        # Remove updaters
        front.remove_updater(update_front)
        back.remove_updater(update_back)
        left.remove_updater(update_left)
        right.remove_updater(update_right)
        top.remove_updater(update_top)
        
        # 4. Rotate entire figure 90 degrees clockwise
        all_faces = VGroup(bottom, top, front, back, left, right)
        
        self.play(
            Rotate(all_faces, angle=-90 * DEGREES, axis=OUT, about_point=ORIGIN),
            run_time=2,
            rate_func=smooth
        )
        
        self.wait(1)
        
        # 5. Transform into Shapes (Triangle, Circle, Cone)
        # Identify parts based on rotated position:
        # Left Part: Front (now at x approx -2)
        # Middle Part: Bottom (0,0) + Left (0,2) + Right (0,-2)
        # Right Part: Back (2,0) + Top (4,0)
        
        # Define Targets
        
        # 1. Triangle (Left)
        triangle = Triangle(color=BLUE, fill_opacity=0.5)
        triangle.set_height(side_length)
        # Move further left for better spacing
        triangle.move_to(LEFT * 4)
        # Ensure it's on the same z-plane
        triangle.set_z(bottom.get_z())
        
        # 2. Circle (Middle)
        circle = Circle(radius=side_length/2, color=BLUE, fill_opacity=0.5)
        circle.move_to(ORIGIN)
        circle.set_z(bottom.get_z())
        
        # 3. Cone (Right)
        # Adjusted position to match user's measured spacing (6.5cm vs 7cm)
        # 4.0 * (6.5 / 7.0) approx 3.714
        cone_position = RIGHT * 3.5
        
        # Cone: radius=1, height=2. 
        # "Side view": Pointing UP (axis along Y).
        # We want the tip to point UP relative to the camera view (which is looking down Z, so Y is UP).
        cone = Cone(base_radius=side_length/2, height=side_length, direction=UP)
        cone.set_color(BLUE)
        cone.set_fill(opacity=0.5) # Transparent
        cone.move_to(cone_position)
        
        # Adjust Z to match the plane
        cone.set_z(bottom.get_z())
        
        self.play(
            ReplacementTransform(front, triangle),
            ReplacementTransform(VGroup(bottom, left, right), circle),
            ReplacementTransform(VGroup(back, top), cone),
            run_time=2
        )
        
        # 6. Detailed Animations for Shapes (8-11s)
        
        # --- Triangle Animation ---
        # d (base), h (height)
        d_line = Line(triangle.get_corner(DL), triangle.get_corner(DR), color=WHITE)
        h_line = DashedLine(triangle.get_top(), [triangle.get_top()[0], triangle.get_bottom()[1], triangle.get_center()[2]], color=WHITE)
        
        d_label = MathTex("d", color=WHITE).next_to(d_line, DOWN, buff=0.1)
        h_label = MathTex("h", color=WHITE).next_to(h_line, RIGHT, buff=0.1)
        
        tri_formula = MathTex(r"{1 \over 2}", "d", "h")
        tri_formula[0].set_color(YELLOW)
        tri_formula[1].set_color(WHITE)
        tri_formula[2].set_color(WHITE)
        tri_formula.next_to(d_label, DOWN, buff=0.1)
        
        # Rectangle (Transparent)
        rect = Rectangle(width=triangle.width, height=triangle.height, color=WHITE, stroke_opacity=0.5)
        rect.move_to(triangle)
        
        self.play(Create(d_line), Create(h_line), Write(d_label), Write(h_label), run_time=0.5)
        
        # d copies to top, h copies to sides
        d_copy = d_line.copy()
        h_copy1 = h_line.copy()
        h_copy2 = h_line.copy()
        
        self.play(
            Write(tri_formula),
            Transform(d_copy, Line(rect.get_corner(UL), rect.get_corner(UR), color=WHITE)),
            Transform(h_copy1, Line(rect.get_corner(UL), rect.get_corner(DL), color=WHITE)),
            Transform(h_copy2, Line(rect.get_corner(UR), rect.get_corner(DR), color=WHITE)),
            Create(rect),
            run_time=0.5
        )
        
        # --- Circle Animation ---
        # r (radius)
        c_center = circle.get_center()
        c_radius = circle.radius
        r_horiz = Line(c_center, c_center + RIGHT * c_radius, color=WHITE)
        r_vert = Line(c_center, c_center + UP * c_radius, color=WHITE)
        
        r_label_h = MathTex("r", color=WHITE).scale(0.8).next_to(r_horiz, DOWN, buff=0.05)
        r_label_v = MathTex("r", color=WHITE).scale(0.8).next_to(r_vert, LEFT, buff=0.05)
        
        # r^2 Square
        square_r = Square(side_length=c_radius, color=WHITE, fill_opacity=0.3)
        # Align bottom-left to center
        square_r.move_to(c_center + np.array([c_radius/2, c_radius/2, 0]))
        
        circ_formula = MathTex(r"\pi", "r^2")
        circ_formula[0].set_color(YELLOW)
        circ_formula[1].set_color(WHITE)
        circ_formula.next_to(circle, DOWN, buff=0.5)
        
        self.play(Create(r_horiz), Create(r_vert), Write(r_label_h), Write(r_label_v), run_time=0.5)
        self.play(Create(square_r), Write(circ_formula), run_time=0.5)
        
        # Melt into circle (Transform square to a filled circle matching the original)
        self.play(
            ReplacementTransform(square_r, circle.copy().set_fill(BLUE, 0.8)),
            run_time=1
        )
        
        # --- Cone Animation ---
        # S (base), h (height)
        # Force alignment using EXPLICIT cone_position variable as per user request
        # User reported cone.get_center() might be off-center relative to visual axis
        
        # Recalculate intended center based on cone_position and Z-plane
        target_cone_center = RIGHT * 3.81
        
        cone_bottom_target = target_cone_center + DOWN * side_length / 2
        cone_top_target = target_cone_center + UP * side_length / 2
        
        s_label = MathTex("S", color=WHITE)
        s_label.next_to(cone, DOWN, buff=0.1)
        # Correct X alignment to match intended center
        s_label.set_x(target_cone_center[0])
        
        h_line_cone = DashedLine(cone_bottom_target, cone_top_target, color=WHITE)
        h_label_cone = MathTex("h", color=WHITE).next_to(h_line_cone, RIGHT, buff=0.1)
        
        cone_formula = MathTex(r"{1 \over 3}", "S", "h")
        cone_formula[0].set_color(YELLOW)
        cone_formula[1].set_color(WHITE)
        cone_formula[2].set_color(WHITE)
        cone_formula.next_to(s_label, DOWN, buff=0.1)
        # Correct X alignment to match intended center
        cone_formula.set_x(target_cone_center[0])
        
        # Cylinder Formation
        # Base S moves up to form top face
        # We simulate this by creating a cylinder
        cylinder = Cylinder(radius=side_length/2, height=side_length, direction=UP)
        cylinder.set_color(BLUE).set_opacity(0.3) # Transparent
        # Explicitly align with intended center
        cylinder.move_to(target_cone_center)
        
        # Animation: S moves up
        # Create a copy of the base (visualized as a line/ellipse at bottom)
        # Use the bottom corners of the cone bounding box for S copy start
        s_copy = Line(cone_bottom_target + LEFT * side_length/2, cone_bottom_target + RIGHT * side_length/2, color=BLUE)
        s_copy_target = Line(cylinder.get_corner(UL), cylinder.get_corner(UR), color=BLUE)
        
        self.play(Create(h_line_cone), Write(h_label_cone), Write(s_label), run_time=0.5)
        self.play(
            Write(cone_formula),
            TransformFromCopy(s_copy, s_copy_target),
            FadeIn(cylinder),
            run_time=0.5
        )
        
        # Wait 7 seconds as requested BEFORE the new animations
        self.wait(7)
        
        # 7. Emphasis Animations
        # Part 1: Emphasize Geometric Shapes and Terms (d, h, r^2, S, h)
        # Duration: 2s
        
        # Triangle: rect, d, h
        tri_group = VGroup(rect, tri_formula[1], tri_formula[2]) # rect, d, h
        
        # Circle: square (we need to recreate it temporarily or use the circle that came from it), r^2
        # The square_r melted into circle. Let's flash the circle and r^2
        # Or better, recreate the square outline momentarily
        square_outline = Square(side_length=c_radius, color=WHITE, fill_opacity=0).move_to(c_center + np.array([c_radius/2, c_radius/2, 0]))
        circ_group = VGroup(square_outline, circ_formula[1]) # square, r^2
        
        # Cone: cylinder, S, h
        cone_group = VGroup(cylinder, cone_formula[1], cone_formula[2]) # cylinder, S, h
        
        self.play(
            Indicate(tri_group, color=YELLOW, scale_factor=1.1),
            FadeIn(square_outline, run_time=0.5),
            Indicate(circ_formula[1], color=YELLOW, scale_factor=1.1),
            Indicate(cone_group, color=YELLOW, scale_factor=1.05), # Cylinder is big, scale less
            run_time=2
        )
        self.play(FadeOut(square_outline), run_time=0.1)
        
        # Part 2: Emphasize Coefficients (1/2, pi, 1/3)
        # Duration: 2s
        
        coeff_tri = tri_formula[0] # 1/2
        coeff_circ = circ_formula[0] # pi
        coeff_cone = cone_formula[0] # 1/3
        
        self.play(
            Wiggle(coeff_tri, scale_value=1.5, rotation_angle=0.1*TAU),
            Wiggle(coeff_circ, scale_value=1.5, rotation_angle=0.1*TAU),
            Wiggle(coeff_cone, scale_value=1.5, rotation_angle=0.1*TAU),
            run_time=2
        )
        
        # 8. Circle Expansion Animation (r^2 -> d^2)
        # Wait 12 seconds
        self.wait(12)
        
        # Recreate the r^2 square (side_length = c_radius)
        # It was originally positioned at c_center + [r/2, r/2, 0]
        # Bottom-left corner is at c_center
        
        r_square_final = Square(side_length=c_radius, color=WHITE, fill_opacity=0.3)
        r_square_final.move_to(c_center + np.array([c_radius/2, c_radius/2, 0]))
        
        self.play(FadeIn(r_square_final), run_time=0.5)
        
        # Transform into circumscribed square (d^2)
        # Side length becomes d = 2*r
        # Center moves to c_center (since it circumscribes the circle)
        # The user said: "move the bottom-left vertex (at circle center) diagonally DL by sqrt(2)*r"
        # Since r is radius, sqrt(2)*r is exactly the diagonal distance from center to new corner position
        # The new square will be centered at c_center with side_length = 2*r
        
        d_square = Square(side_length=2*c_radius, color=WHITE, fill_opacity=0.3)
        d_square.move_to(c_center)
        
        # Formula transformation: pi r^2 -> pi/4 d^2
        circ_formula_new = MathTex(r"{\pi \over 4}", "d^2")
        circ_formula_new[0].set_color(YELLOW)
        circ_formula_new[1].set_color(WHITE)
        circ_formula_new.next_to(circle, DOWN, buff=0.5)
        
        # We need to replace circ_formula with circ_formula_new
        # r^2 corresponds to d^2 part roughly
        
        self.play(
            Transform(r_square_final, d_square),
            TransformMatchingTex(circ_formula, circ_formula_new),
            run_time=2
        )
        
        self.wait(5)
