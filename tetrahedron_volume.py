from manim import *

class TetrahedronVolume(ThreeDScene):
    def construct(self):
        # 1. Setup Scene
        self.set_camera_orientation(phi=75 * DEGREES, theta=-30 * DEGREES)
        
        # Parameters
        base_z = -2
        h_val = 4
        initial_v_pos = np.array([0, 0, base_z + h_val])
        
        # Base Vertices (Ordinary Triangle - Irregular)
        # Using arbitrary coordinates to form a non-regular triangle
        A = np.array([-3, -1, base_z])
        B = np.array([2.5, -2.5, base_z])
        C = np.array([1, 2.5, base_z])
        
        # Trackers
        v_x = ValueTracker(initial_v_pos[0])
        v_y = ValueTracker(initial_v_pos[1])
        plane_z = ValueTracker(base_z) # Starts at base
        
        # Dynamic Vertex
        def get_v():
            return np.array([v_x.get_value(), v_y.get_value(), base_z + h_val])
            
        # Helper: Create Tetrahedron
        def create_tetrahedron(A, B, C, V, color=BLUE_E, opacity=0.3):
            # Faces
            f1 = Polygon(A, B, C, fill_color=color, fill_opacity=opacity, stroke_width=0)
            f2 = Polygon(A, B, V, fill_color=color, fill_opacity=opacity, stroke_width=0)
            f3 = Polygon(B, C, V, fill_color=color, fill_opacity=opacity, stroke_width=0)
            f4 = Polygon(C, A, V, fill_color=color, fill_opacity=opacity, stroke_width=0)
            
            # Edges
            edges = VGroup(
                Line(A, B), Line(B, C), Line(C, A),
                Line(A, V), Line(B, V), Line(C, V)
            ).set_color(WHITE).set_stroke(width=2)
            
            return VGroup(f1, f2, f3, f4, edges)

        # Main Tetrahedron
        tetrahedron = always_redraw(lambda: create_tetrahedron(A, B, C, get_v()))
        self.add(tetrahedron)
        
        # Height h (White Dashed)
        # From V to Base Plane Projection
        def get_h_line():
            V = get_v()
            base_pt = np.array([V[0], V[1], base_z])
            line = DashedLine(V, base_pt, color=WHITE)
            # Label perpendicular to base (billboard style)
            label = MathTex("h", color=WHITE).scale(0.8)
            # Make label face the camera
            label.rotate(90 * DEGREES, axis=RIGHT) # Upright
            # Rotate to face camera azimuth (approximate)
            # Camera theta is -30 degrees. We rotate label to match.
            label.rotate(30 * DEGREES, axis=UP) 
            label.next_to(line, RIGHT, buff=0.1)
            return VGroup(line, label)
            
        h_line_group = always_redraw(get_h_line)
        self.add(h_line_group)
        
        # Base Contact Point (Intersection of h and base)
        base_contact_point = always_redraw(lambda: Dot3D(
            np.array([v_x.get_value(), v_y.get_value(), base_z]), 
            color=WHITE, radius=0.08
        ))
        self.add(base_contact_point)
        
        self.wait(1)
        
        # Blue Plane at Base (No Grid)
        grid_plane = Surface(
            lambda u, v: np.array([u, v, base_z]),
            u_range=[-8, 8],
            v_range=[-6, 6],
            fill_opacity=0.2,
            fill_color=BLUE,
            checkerboard_colors=None,
            stroke_width=0
        )
        self.play(Create(grid_plane))
        self.wait(0.5)
        
        # Moving Plane (Blue No-Grid)
        # "Copy a smaller no-grid blue plane"
        # We make it slightly smaller to distinguish
        moving_plane = always_redraw(lambda: Surface(
            lambda u, v: np.array([u, v, plane_z.get_value()]),
            u_range=[-6, 6],
            v_range=[-4, 4],
            fill_opacity=0.2,
            fill_color=BLUE,
            checkerboard_colors=None,
            stroke_width=0
        ))
        self.play(Create(moving_plane))
        
        # Height x (Blue Dashed)
        # From V to Moving Plane
        def get_x_line():
            V = get_v()
            z = plane_z.get_value()
            if z >= V[2]: return VGroup() # Don't show if plane above vertex
            
            plane_pt = np.array([V[0], V[1], z])
            line = DashedLine(V, plane_pt, color=BLUE)
            # Label perpendicular to base
            label = MathTex("x", color=BLUE).scale(0.8)
            # Make label face the camera
            label.rotate(90 * DEGREES, axis=RIGHT) # Upright
            # Rotate to face camera azimuth (approximate)
            label.rotate(30 * DEGREES, axis=UP)
            label.next_to(line, LEFT, buff=0.1)
            return VGroup(line, label)
            
        x_line_group = always_redraw(get_x_line)
        self.add(x_line_group)

        # Counter for x height
        # x starts at h (when plane at base) and goes to 0 (when plane at vertex)
        # Distance x = V[2] - z
        # Ratio = x / h
        # "固定在屏幕左上角的计数器的h前面" -> x = 0.xx h
        x_counter = DecimalNumber(1.0, num_decimal_places=2, color=BLUE)
        x_label_text = MathTex("x =", color=BLUE)
        h_suffix = MathTex("h", color=BLUE)
        
        counter_group = VGroup(x_label_text, x_counter, h_suffix).arrange(RIGHT, buff=0.1)
        counter_group.to_corner(UL).shift(RIGHT*0.5 + DOWN*0.5)
        
        # Add background rectangle for better visibility if needed, but not requested.
        self.add_fixed_in_frame_mobjects(counter_group)
        
        def update_x_counter(mob):
            V = get_v()
            z = plane_z.get_value()
            current_x = V[2] - z
            total_h = V[2] - base_z
            ratio = current_x / total_h
            if ratio < 0: ratio = 0
            mob.set_value(ratio)
            
        x_counter.add_updater(update_x_counter)
        
        # Yellow Cross Section
        def get_cross_section():
            V = get_v()
            z = plane_z.get_value()
            
            # Factor: 0 at vertex, 1 at base
            total_h = V[2] - base_z
            current_h = V[2] - z
            
            if abs(total_h) < 1e-6: return VGroup()
            factor = current_h / total_h
            
            if factor < 0.01: return VGroup()
            
            pa = V + factor * (A - V)
            pb = V + factor * (B - V)
            pc = V + factor * (C - V)
            
            poly = Polygon(pa, pb, pc, color=YELLOW, fill_color=YELLOW, fill_opacity=0.5, stroke_width=2)
            return poly
            
        cross_section = always_redraw(get_cross_section)
        self.add(cross_section)
        
        # Animation: Move Moving Plane
        # 1. Up to Vertex (h to 0) - Wait, x is distance from V to plane.
        # If plane is at base, x=h.
        # "Blue plane moves up to vertex" -> x goes from h to 0.
        
        self.play(plane_z.animate.set_value(base_z + h_val), run_time=3)
        self.wait(0.5)
        
        # 2. Back to h/2
        target_z_half = base_z + 0.5 * h_val
        self.play(plane_z.animate.set_value(target_z_half), run_time=2)
        self.wait(1)
        
        # Change camera view to top view to better see the cross-section
        self.move_camera(phi=20 * DEGREES, theta=-45 * DEGREES, run_time=2)
        
        # Shearing Phase
        # "End point moves on blue grid plane in 3 directions"
        # Maintain h (height of V relative to base).
        # We move v_x and v_y.
        
        # Direction 1: Right
        self.play(
            v_x.animate.set_value(initial_v_pos[0] + 3),
            run_time=2
        )
        self.wait(0.5)
        
        # Direction 2: Top Left
        self.play(
            v_x.animate.set_value(initial_v_pos[0] - 2),
            v_y.animate.set_value(initial_v_pos[1] + 2),
            run_time=2
        )
        self.wait(0.5)
        
        # Direction 3: Bottom Left (Back near center but offset)
        self.play(
            v_x.animate.set_value(initial_v_pos[0] - 1),
            v_y.animate.set_value(initial_v_pos[1] - 2),
            run_time=2
        )
        self.wait(1)
        
        # Return to center
        self.play(
            v_x.animate.set_value(initial_v_pos[0]),
            v_y.animate.set_value(initial_v_pos[1]),
            run_time=2
        )
        
        # Phase 9: Conclusion - Volume depends only on Base and Height
        
        # 1. Restore Camera to original position
        self.move_camera(phi=75 * DEGREES, theta=-30 * DEGREES, run_time=2)
        
        # 2. Remove auxiliary plane at h/2 (and related elements)
        # "去掉位于h/2的辅助平面"
        # User requested to KEEP the yellow cross section at h/2.
        # So we only fade out the moving_plane (blue) and the x_line/counter.
        # We need to recreate the h/2 cross section as a static (or always_redraw) object 
        # that persists, because 'cross_section' depends on plane_z.
        # Actually 'cross_section' is always_redraw dependent on plane_z.
        # At this point plane_z is at h/2.
        # So if we just DON'T fade out cross_section, it will stay at h/2 
        # (as long as we don't move plane_z).
        # But wait, we are fading out 'moving_plane' which is the blue plane.
        # 'cross_section' is the yellow polygon.
        
        self.play(
            FadeOut(moving_plane),
            # FadeOut(cross_section), # KEEP THIS
            FadeOut(x_line_group),
            FadeOut(counter_group), 
            run_time=1
        )
        
        # 3. Add 1/4h and 3/4h cross sections inside
        # 1/4 h from vertex -> z = V[2] - 0.25 * h
        # 3/4 h from vertex -> z = V[2] - 0.75 * h
        
        def get_internal_section(fraction):
            V = get_v()
            h = V[2] - base_z
            z_pos = V[2] - fraction * h
            
            # factor = fraction (distance from vertex / total height)
            # Actually factor in get_cross_section was (V[2]-z)/(V[2]-base_z)
            # If z = V[2] - f*h, then V[2]-z = f*h. factor = f*h/h = f.
            factor = fraction
            
            pa = V + factor * (A - V)
            pb = V + factor * (B - V)
            pc = V + factor * (C - V)
            
            poly = Polygon(pa, pb, pc, color=YELLOW, fill_color=YELLOW, fill_opacity=0.5, stroke_width=2)
            return poly

        section_1_4 = always_redraw(lambda: get_internal_section(0.25))
        section_3_4 = always_redraw(lambda: get_internal_section(0.75))
        
        self.play(
            Create(section_1_4),
            Create(section_3_4),
            run_time=1
        )
        
        # 4. Move Vertex "everywhere" (Shearing) to show volume invariance
        # "高四处移动" - Moving the vertex (and thus the height line) around
        # keeping z (height length) constant.
        
        # Move 1: Far Right Back
        self.play(
            v_x.animate.set_value(initial_v_pos[0] + 4),
            v_y.animate.set_value(initial_v_pos[1] + 2),
            run_time=2
        )
        
        # Move 2: Far Left Front
        self.play(
            v_x.animate.set_value(initial_v_pos[0] - 4),
            v_y.animate.set_value(initial_v_pos[1] - 3),
            run_time=2
        )
        
        # Move 3: Back to Center
        self.play(
            v_x.animate.set_value(initial_v_pos[0]),
            v_y.animate.set_value(initial_v_pos[1]),
            run_time=2
        )
        
        self.wait(3)

