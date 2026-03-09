from manim import *

class ConeVolume(ThreeDScene):
    def construct(self):
        # Configuration
        d_unit = 1.0  # Vertical distance unit
        y_start = 3.0 # Position of 0d
        k_factor = 0.5 # Coefficient k
        
        # Positions
        # 0d: y=3
        # 1d: y=2
        # ...
        # 5d: y=-2
        
        # ==========================================
        # Phase 1: Falling Circle & Axis
        # ==========================================
        
        # Initial Camera: Front View
        self.set_camera_orientation(phi=0, theta=-90*DEGREES)
        
        # Create circle at 0d (Hollow White Circle)
        circle = Circle(radius=0.1, color=WHITE, stroke_width=2).set_fill(opacity=0)
        circle.move_to([0, y_start, 0])
        
        # Label 0d
        label_0d = MathTex("0d").scale(0.8)
        label_0d.next_to(circle, LEFT, buff=0.3)
        
        self.play(FadeIn(circle), Write(label_0d))
        self.wait(1)
        
        # Axis Line
        path = Line(start=[0, y_start, 0], end=[0, y_start - 5 * d_unit, 0], color=WHITE)
        
        # Labels for 1d to 5d
        labels = []
        for i in range(1, 6):
            y_pos = y_start - i * d_unit
            lbl = MathTex(f"{i}d").scale(0.8)
            lbl.move_to([label_0d.get_center()[0], y_pos, 0])
            labels.append(lbl)
            
        # Animation: Physics-based Fall
        T_total = 2.0
        accel = 2.5
        
        checkpoint_times = []
        for i in range(1, 6):
            dist = i * 1.0
            t = np.sqrt(2 * dist / accel)
            checkpoint_times.append(t)
            
        # Create a ValueTracker for time
        time_tracker = ValueTracker(0)
        
        # Updater for circle position
        def update_circle(mob):
            t = time_tracker.get_value()
            new_y = y_start - 0.5 * accel * t**2
            if new_y < y_start - 5 * d_unit:
                new_y = y_start - 5 * d_unit
            mob.move_to([0, new_y, 0])
            
        # Updater for path (plumb line)
        def update_path(mob):
            curr_y = circle.get_center()[1]
            start_point = np.array([0, y_start, 0])
            end_point = np.array([0, curr_y, 0])
            mob.put_start_and_end_on(start_point, end_point)

        circle.add_updater(update_circle)
        
        dynamic_line = Line([0, y_start, 0], [0, y_start-0.001, 0], color=WHITE)
        dynamic_line.add_updater(update_path)
        
        self.add(dynamic_line)
        
        prev_t = 0
        label_group = VGroup(label_0d)
        
        for i in range(5):
            target_t = checkpoint_times[i]
            dt = target_t - prev_t
            
            self.play(
                time_tracker.animate.set_value(target_t),
                run_time=dt,
                rate_func=linear
            )
            
            self.add(labels[i])
            label_group.add(labels[i])
            
            prev_t = target_t
            
        circle.remove_updater(update_circle)
        dynamic_line.remove_updater(update_path)
        
        # Ensure final state is clean
        circle.move_to([0, y_start - 5 * d_unit, 0])
        dynamic_line.put_start_and_end_on([0, y_start, 0], [0, y_start - 5 * d_unit, 0])
        
        # ==========================================
        # Phase 2: Horizontal Lines & Linear Growth
        # ==========================================
        
        horizontal_lines = VGroup()
        line_labels = VGroup()
        
        # 1d to 5d
        for i in range(1, 6):
            y_pos = y_start - i * d_unit
            # Length is proportional to i (Linear growth for Cone)
            # length = k * i * d
            length = k_factor * i * d_unit
            
            # Create horizontal line
            h_line = Line([0, y_pos, 0], [length, y_pos, 0], color=BLUE)
            
            # Get the current label "id"
            old_label = labels[i-1] 
            
            # Create new label "k * id"
            # Display as k1d, k2d...
            new_label = MathTex(f"k{i}d", color=BLUE).scale(0.6)
            new_label.next_to(h_line, UP, buff=0.1)
            
            # Animate
            self.play(
                Create(h_line),
                TransformFromCopy(old_label, new_label),
                run_time=0.8
            )
            
            horizontal_lines.add(h_line)
            line_labels.add(new_label)
            
        # Draw linear line x = k*y (relative to top)
        # x(t) = k * t * d_unit
        # y(t) = y_start - t * d_unit
        linear_curve = ParametricFunction(
            lambda t: np.array([k_factor * t * d_unit, y_start - t * d_unit, 0]),
            t_range=[0, 5],
            color=YELLOW
        )
        
        self.play(Create(linear_curve), run_time=1.5)
        self.wait(0.5)
            
        # ==========================================
        # Phase 3: Volume Generation
        # ==========================================
        
        # Rotate Camera
        self.move_camera(phi=-13*DEGREES, theta=-90*DEGREES, run_time=2)
        
        slices = VGroup()
        
        for i in range(4, -1, -1):
            k_idx = i + 1 # 5, 4, 3, 2, 1
            
            line = horizontal_lines[i]
            label = line_labels[i]
            
            # Transform Label: k*id -> pi (k*id)^2
            target_tex_str = r"\pi (k" + f"{k_idx}d" + r")^2"
            target_label = MathTex(target_tex_str, color=YELLOW).scale(0.6)
            target_label.next_to(line, RIGHT, buff=0.2)
            
            self.play(Transform(label, target_label))
            
            # Rotate Line & Create Disk
            radius = k_factor * k_idx * d_unit
            disk = Circle(radius=radius, color=BLUE_E, fill_opacity=0.5, stroke_color=BLUE)
            disk.rotate(90*DEGREES, axis=X_AXIS)
            disk.move_to(line.get_start()) 
            
            self.play(
                Rotate(line, angle=-2*PI, axis=UP, about_point=line.get_start()),
                Create(disk),
                run_time=1.0
            )
            
            slices.add(disk)
            self.wait(0.5)
            
        self.wait(1)
        
        # ==========================================
        # Phase 4: Cylinder Comparison
        # ==========================================
        
        scene_group = VGroup(
            circle, 
            dynamic_line, 
            label_0d, 
            *labels, 
            horizontal_lines, 
            line_labels, 
            linear_curve, 
            slices
        )
        
        # Shift everything LEFT by 4 units
        self.play(scene_group.animate.shift(LEFT * 4), run_time=2)
        
        # Largest slice is the first one in slices (index 0, corresponding to 5d)
        largest_slice = slices[0]
        
        # Create cylinder slices (Right side)
        cylinder_slices = VGroup()
        cylinder_x = 4.0 
        
        for i in range(6):
            y_pos = y_start - i * d_unit
            # Copy largest slice (radius = k*5d)
            new_slice = largest_slice.copy()
            target_pos = np.array([cylinder_x, y_pos, 0])
            new_slice.move_to(target_pos)
            cylinder_slices.add(new_slice)
            
        self.play(
            AnimationGroup(
                *[TransformFromCopy(largest_slice, s) for s in cylinder_slices],
                lag_ratio=0.1
            ),
            run_time=2
        )
        
        self.wait(1)
        
        # ==========================================
        # Phase 5: Label Alignment & Comparison
        # ==========================================
        
        # 1. Add labels to cylinder slices
        cylinder_labels = VGroup()
        label_5d_text = r"\pi (k5d)^2"
        
        for i, slice_obj in enumerate(cylinder_slices):
            lbl = MathTex(label_5d_text, color=YELLOW).scale(0.6)
            lbl.next_to(slice_obj, LEFT, buff=0.2)
            cylinder_labels.add(lbl)
            
        self.play(Write(cylinder_labels), run_time=1.5)
        self.wait(0.5)
        
        # 2. Align left-side labels vertically
        bottom_label = line_labels[4]
        target_x = bottom_label.get_center()[0]
        
        anims = []
        for i in range(4):
            lbl = line_labels[i]
            target_pos = np.array([target_x, lbl.get_center()[1], lbl.get_center()[2]])
            anims.append(lbl.animate.move_to(target_pos))
            
        self.play(*anims, run_time=1.5)
        self.wait(0.5)
        
        # 3. Add 0d label at the top for Cone
        label_0d_cone = MathTex(r"\pi (k0d)^2", color=YELLOW).scale(0.6)
        label_0d_cone.move_to(np.array([target_x, y_start, 0]))
        
        self.play(Write(label_0d_cone))
        self.wait(1)
        
        # ==========================================
        # Phase 6: Simplification
        # ==========================================
        
        # Left column: 0d to 5d
        left_labels = [label_0d_cone] + [line_labels[i] for i in range(5)]
        # Right column: all 5d
        right_labels = [cylinder_labels[i] for i in range(6)]
        
        # Step 1: Remove pi
        # pi (k*id)^2 -> (k*id)^2
        new_left_1 = []
        new_right_1 = []
        anims_1 = []
        
        for k in range(6):
            # Left
            tex = r"(k" + f"{k}d" + r")^2"
            new_lbl = MathTex(tex, color=YELLOW).scale(0.6)
            new_lbl.move_to(left_labels[k])
            anims_1.append(ReplacementTransform(left_labels[k], new_lbl))
            new_left_1.append(new_lbl)
            
            # Right
            tex_r = r"(k5d)^2"
            new_lbl_r = MathTex(tex_r, color=YELLOW).scale(0.6)
            new_lbl_r.move_to(right_labels[k])
            anims_1.append(ReplacementTransform(right_labels[k], new_lbl_r))
            new_right_1.append(new_lbl_r)
            
        self.play(*anims_1, run_time=1.5)
        self.wait(0.5)
        
        left_labels = new_left_1
        right_labels = new_right_1
        
        # Step 2: Expand Squares
        # (k*id)^2 -> k^2 * i^2 * d^2
        new_left_2 = []
        new_right_2 = []
        anims_2 = []
        
        for k in range(6):
            # Left
            tex = f"k^2{k}^2d^2"
            new_lbl = MathTex(tex, color=YELLOW).scale(0.6)
            new_lbl.move_to(left_labels[k])
            anims_2.append(ReplacementTransform(left_labels[k], new_lbl))
            new_left_2.append(new_lbl)
            
            # Right
            tex_r = r"k^2 5^2 d^2"
            new_lbl_r = MathTex(tex_r, color=YELLOW).scale(0.6)
            new_lbl_r.move_to(right_labels[k])
            anims_2.append(ReplacementTransform(right_labels[k], new_lbl_r))
            new_right_2.append(new_lbl_r)
            
        self.play(*anims_2, run_time=1.5)
        self.wait(0.5)
        
        left_labels = new_left_2
        right_labels = new_right_2
        
        # Step 3: Remove k^2 and d^2
        # k^2 * i^2 * d^2 -> i^2
        new_left_3 = []
        new_right_3 = []
        anims_3 = []
        
        for k in range(6):
            # Left
            tex = f"{k}^2"
            new_lbl = MathTex(tex, color=YELLOW).scale(0.6)
            new_lbl.move_to(left_labels[k])
            anims_3.append(ReplacementTransform(left_labels[k], new_lbl))
            new_left_3.append(new_lbl)
            
            # Right
            tex_r = "5^2"
            new_lbl_r = MathTex(tex_r, color=YELLOW).scale(0.6)
            new_lbl_r.move_to(right_labels[k])
            anims_3.append(ReplacementTransform(right_labels[k], new_lbl_r))
            new_right_3.append(new_lbl_r)
            
        self.play(*anims_3, run_time=1.5)
        
        left_labels = new_left_3
        right_labels = new_right_3
        
        self.wait(1)
        
        # ==========================================
        # Phase 7: Summation & Generalization
        # ==========================================
        
        # 1. Add + signs
        plus_signs = VGroup()
        for i in range(5):
            p = MathTex("+", color=YELLOW).scale(0.6)
            top = left_labels[i]
            bottom = left_labels[i+1]
            p.move_to((top.get_center() + bottom.get_center()) / 2)
            plus_signs.add(p)
            
        for i in range(5):
            p = MathTex("+", color=YELLOW).scale(0.6)
            top = right_labels[i]
            bottom = right_labels[i+1]
            p.move_to((top.get_center() + bottom.get_center()) / 2)
            plus_signs.add(p)
            
        self.play(Write(plus_signs), run_time=1.0)
        
        # 2. Add = 1/3
        eq_third = MathTex(r"= \frac{1}{3}", color=YELLOW).scale(1.5)
        eq_third.move_to([0, 0.5, 0]) 
        
        self.play(Write(eq_third))
        self.wait(1)
        
        # 3. Transform to Generalization Text
        t1_text = Text("项数", font_size=24, color=WHITE)
        t1_math = MathTex("A = 6", color=YELLOW)
        g1 = VGroup(t1_text, t1_math).arrange(RIGHT)
        
        t2_text = Text("固定最大项", font_size=24, color=WHITE)
        t2_math = MathTex("m", color=YELLOW)
        g2 = VGroup(t2_text, t2_math).arrange(RIGHT)
        
        t3_text = Text("间隔", font_size=24, color=WHITE)
        t3_math = MathTex(r"d = \frac{5}{m}", color=YELLOW)
        g3 = VGroup(t3_text, t3_math).arrange(RIGHT)
        
        final_text_group = VGroup(g1, g2, g3).arrange(DOWN, buff=0.5)
        final_text_group.move_to([0, 1, 0])
        
        sources = VGroup(
            *left_labels,
            *right_labels,
            plus_signs,
            eq_third
        )
        
        self.play(
            ReplacementTransform(sources, final_text_group),
            run_time=2.0
        )
        
        self.wait(1)
        
        # ==========================================
        # Phase 8: Limit Process (Infinity)
        # ==========================================
        
        # 1. Clean up
        cleanup_group = VGroup(
            label_0d,
            *labels, 
            circle,
            dynamic_line,
            linear_curve,
            horizontal_lines
        )
        
        self.play(FadeOut(cleanup_group), run_time=1.0)
        
        # 2. Refine Slices
        steps = [12, 24, 48, 96]
        d_texts = ["11/m", "23/m", "47/m", "95/m"]
        
        # Helper to create cone slices
        def create_cone_slices(n_slices):
            new_group = VGroup()
            dh = 5.0 / (n_slices - 1)
            
            for i in range(n_slices):
                y = 3.0 - i * dh
                # Radius for cone is linear.
                # Max radius (at bottom, drop=5) is k * 5.
                # Current drop is i * dh.
                # Radius = k * drop = k * i * dh.
                radius = k_factor * i * dh
                
                disk = Circle(radius=radius, color=BLUE_E, fill_opacity=0.5, stroke_width=1, stroke_color=BLUE)
                disk.rotate(90*DEGREES, axis=X_AXIS)
                disk.move_to(np.array([-4, y, 0]))
                new_group.add(disk)
            return new_group

        # Helper to create cylinder slices
        def create_cylinder_slices(n_slices):
            new_group = VGroup()
            dh = 5.0 / (n_slices - 1)
            # Cylinder radius is fixed at max cone radius
            max_radius = k_factor * 5.0
            
            for i in range(n_slices):
                y = 3.0 - i * dh
                disk = Circle(radius=max_radius, color=BLUE_E, fill_opacity=0.5, stroke_width=1, stroke_color=BLUE)
                disk.rotate(90*DEGREES, axis=X_AXIS)
                disk.move_to(np.array([4.0, y, 0]))
                new_group.add(disk)
            return new_group
            
        current_cone = slices
        current_cylinder = cylinder_slices
        
        for step_val, d_text_val in zip(steps, d_texts):
            new_A = MathTex(f"A = {step_val}", color=YELLOW)
            new_d = MathTex(r"d = \frac{" + str(step_val-1) + r"}{m}", color=YELLOW)
            
            new_A.move_to(t1_math)
            new_d.move_to(t3_math)
            
            new_cone_slices = create_cone_slices(step_val)
            new_cyl_slices = create_cylinder_slices(step_val)
            
            self.play(
                ReplacementTransform(t1_math, new_A),
                ReplacementTransform(t3_math, new_d),
                ReplacementTransform(current_cone, new_cone_slices),
                ReplacementTransform(current_cylinder, new_cyl_slices),
                run_time=1.0
            )
            
            current_cone = new_cone_slices
            current_cylinder = new_cyl_slices
            t1_math = new_A
            t3_math = new_d
            
        # Final Step: Infinity
        new_A_inf = MathTex(r"A = \infty", color=YELLOW)
        new_d_inf = MathTex(r"d = \frac{\infty}{m}", color=YELLOW)
        new_A_inf.move_to(t1_math)
        new_d_inf.move_to(t3_math)
        
        # Smooth Cone Surface
        # x = (k*u) * cos(v)
        # y = 3 - u
        # z = (k*u) * sin(v)
        # u in [0, 5]
        cone_surface = Surface(
            lambda u, v: np.array([
                (k_factor * u) * np.cos(v) - 4,
                3 - u,
                (k_factor * u) * np.sin(v)
            ]),
            u_range=[0, 5],
            v_range=[0, TAU],
            checkerboard_colors=[BLUE_D, BLUE_E],
            resolution=(20, 20),
            fill_opacity=0.8
        )
        
        # Smooth Cylinder Surface
        cylinder_surface = Surface(
            lambda u, v: np.array([
                (k_factor * 5) * np.cos(v) + 4,
                3 - u,
                (k_factor * 5) * np.sin(v)
            ]),
            u_range=[0, 5],
            v_range=[0, TAU],
            checkerboard_colors=[BLUE_D, BLUE_E],
            resolution=(20, 20),
            fill_opacity=0.8
        )
        
        self.play(
            ReplacementTransform(t1_math, new_A_inf),
            ReplacementTransform(t3_math, new_d_inf),
            ReplacementTransform(current_cone, cone_surface),
            ReplacementTransform(current_cylinder, cylinder_surface),
            run_time=2.0
        )
        
        self.wait(1)
        
        # Final Result
        text_group_final = VGroup(
            t1_text, new_A_inf,
            t2_text, t2_math,
            t3_text, new_d_inf
        )
        
        final_result = MathTex(r"= \frac{1}{3}", color=YELLOW).scale(1.5)
        final_result.move_to([0, 1, 0])
        
        self.play(
            ReplacementTransform(text_group_final, final_result),
            run_time=1.5
        )
        
        self.wait(2)