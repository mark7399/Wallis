from manim import *

class ParaboloidVolume(ThreeDScene):
    def construct(self):
        # Configuration
        d_unit = 1.0  # Vertical distance unit
        y_start = 3.0 # Position of 0d
        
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
        # y = y0 - 0.5 * g * t^2
        # We want to fall 5 units. Let's say total time T = 2 seconds.
        # 5 = 0.5 * g * T^2 => 5 = 0.5 * g * 4 => g = 2.5
        # Or just use rate_func=rush_into (which accelerates)
        # But user asked to calculate times for points.
        
        # Let's define the motion manually using a ValueTracker and updater
        # Total distance H = 5
        # Let's fix acceleration g = 2 (arbitrary units/s^2) for nice visual
        # Or fix total time T = 2s.
        # H = 1/2 * a * T^2 => 5 = 0.5 * a * 4 => a = 2.5
        
        T_total = 2.0
        accel = 2.5
        
        # Times to reach each integer distance d:
        # d_i = i * 1.0
        # d_i = 1/2 * a * t_i^2 => t_i = sqrt(2 * d_i / a)
        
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
            # y = y_start - 0.5 * a * t^2
            new_y = y_start - 0.5 * accel * t**2
            # Clamp to bottom
            if new_y < y_start - 5 * d_unit:
                new_y = y_start - 5 * d_unit
            mob.move_to([0, new_y, 0])
            
        # Updater for path (plumb line)
        def update_path(mob):
            # The path should grow from y_start to current circle y
            curr_y = circle.get_center()[1]
            # Ensure we have valid 3D points
            start_point = np.array([0, y_start, 0])
            end_point = np.array([0, curr_y, 0])
            mob.put_start_and_end_on(start_point, end_point)

        circle.add_updater(update_circle)
        
        # We need a dynamic line. 
        # Using a Line with updater is tricky if we want to add it to scene.
        # Better: Initialize line with length 0.
        # Use a tiny length initially to avoid "length 0" issues if any
        dynamic_line = Line([0, y_start, 0], [0, y_start-0.001, 0], color=WHITE)
        dynamic_line.add_updater(update_path)
        
        self.add(dynamic_line)
        
        # We need to trigger labels appearing at specific times.
        # We can use lag_ratio or just scheduled tasks, but in Manim inside construct, 
        # we usually play one animation.
        # We can use a custom Animation class or just a single wait with updates?
        # Or better: AnimationGroup with delays? No, delays are relative.
        
        # Simplest robust way: 
        # Play the time_tracker from 0 to T_total.
        # Use RateFunctions? No, we have discrete events (labels).
        
        # Let's break the animation into segments based on checkpoints.
        # Segment 1: t=0 to t=t1. Circle falls to 1d.
        # Segment 2: t=t1 to t=t2. Circle falls to 2d.
        # ...
        
        prev_t = 0
        label_group = VGroup(label_0d)
        
        for i in range(5):
            target_t = checkpoint_times[i]
            dt = target_t - prev_t
            
            # Animate time tracker for dt seconds
            # Note: We must use linear rate_func for the tracker because physics is in the formula
            self.play(
                time_tracker.animate.set_value(target_t),
                run_time=dt,
                rate_func=linear
            )
            
            # Show label
            # We want it to "float" or "appear". FadeIn is good.
            # We can do it instantly or very fast.
            self.add(labels[i])
            label_group.add(labels[i])
            
            prev_t = target_t
            
        circle.remove_updater(update_circle)
        dynamic_line.remove_updater(update_path)
        
        # Ensure final state is clean
        circle.move_to([0, y_start - 5 * d_unit, 0])
        dynamic_line.put_start_and_end_on([0, y_start, 0], [0, y_start - 5 * d_unit, 0])
        
        # ==========================================
        # Phase 2: Horizontal Lines & Roots
        # ==========================================
        
        horizontal_lines = VGroup()
        root_labels = VGroup()
        
        # 1d to 5d
        for i in range(1, 6):
            y_pos = y_start - i * d_unit
            length = np.sqrt(i) * d_unit # "length is sqrt(1d)" implies proportional to sqrt(i) if d=1
            
            # Create horizontal line
            h_line = Line([0, y_pos, 0], [length, y_pos, 0], color=BLUE)
            
            # Get the current label "id"
            old_label = labels[i-1] # 0-indexed, so labels[0] is 1d
            
            # Create new label "sqrt(id)"
            new_label = MathTex(r"\sqrt{" + f"{i}d" + r"}", color=BLUE).scale(0.6)
            new_label.next_to(h_line, UP, buff=0.1)
            
            # Animate
            self.play(
                Create(h_line),
                TransformFromCopy(old_label, new_label),
                run_time=0.8
            )
            
            horizontal_lines.add(h_line)
            root_labels.add(new_label)
            
        # Draw curve sqrt(x)
        # Coordinates:
        # y goes from y_start (3.0) to y_start - 5 ( -2.0)
        # x (length) goes from 0 to sqrt(5)
        # Let's parameterize by t in [0, 5]
        # x(t) = sqrt(t) * d_unit
        # y(t) = y_start - t * d_unit
        # z(t) = 0
        
        sqrt_curve = ParametricFunction(
            lambda t: np.array([np.sqrt(t) * d_unit, y_start - t * d_unit, 0]),
            t_range=[0, 5],
            color=YELLOW
        )
        
        self.play(Create(sqrt_curve), run_time=1.5)
        self.wait(0.5)
            
        # ==========================================
        # Phase 3: Volume Generation
        # ==========================================
        
        # Rotate Camera
        # phi=75 was steep. Try phi=60 or 55 for "slightly tilted".
        # theta=-45 is standard diagonal view.
        self.move_camera(phi=-13*DEGREES, theta=-90*DEGREES, run_time=2)
        
        # Process from bottom (5d) to top (1d)
        # Indices in lists: 0->1d, 4->5d. So range(4, -1, -1)
        
        # We need to accumulate the volume slices? User doesn't explicitly say "stack them permanently", 
        # but "filling corresponding circular area" implies they stay.
        
        slices = VGroup()
        
        for i in range(4, -1, -1):
            k = i + 1 # k=5, 4, 3, 2, 1
            
            line = horizontal_lines[i]
            label = root_labels[i]
            
            # Transform Label: sqrt(kd) -> pi (sqrt(kd))^2
            # Target tex
            target_tex_str = r"\pi (\sqrt{" + f"{k}d" + r"})^2"
            target_label = MathTex(target_tex_str, color=YELLOW).scale(0.6)
            
            # Position logic
            # The line is along X axis. 
            # We want the label to be readable in the new camera view.
            # Camera is at phi=60, theta=-45.
            # Standard MathTex is in XY plane.
            
            # If we just place it, it might look okay or rotated depending on Manim's 3D handling.
            # To match the "upright" look relative to the screen or the axis labels:
            # The axis labels (1d, 2d...) are in XY plane and were not rotated.
            # So this label should also be in XY plane and not rotated.
            
            # Let's position it to the right of the line in XY plane.
            target_label.next_to(line, RIGHT, buff=0.2)
            
            # The previous code had:
            # target_label.rotate(90*DEGREES, axis=RIGHT) 
            # target_label.rotate(90*DEGREES, axis=X_AXIS)
            # This was rotating it to lie flat on XZ or similar, causing the "inverted" look.
            # We should REMOVE these rotations to keep it upright like the axis labels.
            
            # However, we must ensure it's rendered "on top" or billboarded if desired.
            # If we want it to look exactly like 1d, 2d labels which are in XY plane:
            # Just keeping it in default orientation (XY plane) is correct.
            # But since we moved the camera, XY plane is viewed from an angle.
            # If 1d labels look "correct" (upright relative to world Z), this label should too.
            
            # BUT, Manim's 3D scene sometimes makes text hard to read if not billboarded.
            # If the user says they are "inverted", it means my previous rotation was wrong.
            # So I will remove the explicit rotations.
            
            # To make it face the camera (billboard):
            # target_label.rotate(90*DEGREES, axis=RIGHT) # This makes it face Y- (if camera is there)
            # But the simplest fix for "orientation consistent with axis labels" is to NOT rotate it,
            # because axis labels weren't rotated.
            
            self.play(Transform(label, target_label))
            
            # Rotate Line & Create Disk
            radius = np.sqrt(k) * d_unit
            disk = Circle(radius=radius, color=BLUE_E, fill_opacity=0.5, stroke_color=BLUE)
            # Circle is by default in XY plane. We need it in XZ plane (horizontal slice).
            disk.rotate(90*DEGREES, axis=X_AXIS)
            disk.move_to(line.get_start()) # Center at axis
            
            # Animation:
            # Rotate the line 360 degrees around Y axis
            # Reveal the disk
            
            # Reverse direction: -2*PI instead of 2*PI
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
        
        # Pan Camera to the right to make space
        # Shifting focal point can be tricky in some Manim versions.
        # Alternative robust approach: Shift the entire scene LEFT.
        # This creates the exact same visual effect as moving the camera RIGHT.
        
        # Group all objects
        # circle, dynamic_line, label_0d, labels, horizontal_lines, root_labels, sqrt_curve, slices
        scene_group = VGroup(
            circle, 
            dynamic_line, 
            label_0d, 
            *labels, 
            horizontal_lines, 
            root_labels, 
            sqrt_curve, 
            slices
        )
        
        # Shift everything LEFT by 4 units
        # Original center was x=0. New center x=-4.
        self.play(scene_group.animate.shift(LEFT * 4), run_time=2)
        
        # The largest slice is the first one added to slices (from 5d)
        # Note: slices order is 5d, 4d, 3d, 2d, 1d
        largest_slice = slices[0]
        
        # Create cylinder slices
        cylinder_slices = VGroup()
        
        # We need 6 slices aligned with 0d to 5d
        # y positions are y_start - i * d_unit for i in 0..5
        # Since we shifted scene left by 4, the "right side" is now around x=3 or x=4.
        # Let's put the cylinder at x=3.
        cylinder_x = 4.0 
        
        for i in range(6):
            y_pos = y_start - i * d_unit
            # Create a copy
            new_slice = largest_slice.copy()
            # Move to target position
            # Note: slices are in XZ plane, so move_to works on center
            target_pos = np.array([cylinder_x, y_pos, 0])
            new_slice.move_to(target_pos)
            
            cylinder_slices.add(new_slice)
            
        # Animate creation
        # "Copy out 6 to the right"
        # We transform from the original largest slice to the new stack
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
        
        # 1. Add labels to cylinder slices (Right side)
        # They are all pi(sqrt(5d))^2
        cylinder_labels = VGroup()
        label_5d_text = r"\pi (\sqrt{5d})^2"
        
        for i, slice_obj in enumerate(cylinder_slices):
            lbl = MathTex(label_5d_text, color=YELLOW).scale(0.6)
            # Position to the left of the slice
            lbl.next_to(slice_obj, LEFT, buff=0.2)
            cylinder_labels.add(lbl)
            
        self.play(Write(cylinder_labels), run_time=1.5)
        self.wait(0.5)
        
        # 2. Align left-side labels vertically
        # The target x is the x-position of the bottom label (5d)
        # root_labels indices: 0->1d ... 4->5d
        bottom_label = root_labels[4]
        target_x = bottom_label.get_center()[0]
        
        # Animate 0 to 3 moving to target_x
        anims = []
        for i in range(4):
            lbl = root_labels[i]
            # Keep same Y and Z, only change X
            target_pos = np.array([target_x, lbl.get_center()[1], lbl.get_center()[2]])
            anims.append(lbl.animate.move_to(target_pos))
            
        self.play(*anims, run_time=1.5)
        self.wait(0.5)
        
        # 3. Add 0d label at the top
        # y_pos for 0d is y_start
        label_0d_sq = MathTex(r"\pi (\sqrt{0d})^2", color=YELLOW).scale(0.6)
        # Align with the others
        label_0d_sq.move_to(np.array([target_x, y_start, 0]))
        
        self.play(Write(label_0d_sq))
        self.wait(1)
        
        # ==========================================
        # Phase 6: Simplification
        # ==========================================
        
        # Collect all labels into two lists
        # Left column: label_0d_sq (top), then root_labels (1d to 5d, but root_labels is 0..4)
        # root_labels indices: 0->1d, 1->2d, 2->3d, 3->4d, 4->5d
        # We want top to bottom: 0d, 1d, 2d, 3d, 4d, 5d
        left_labels = [label_0d_sq] + [root_labels[i] for i in range(5)]
        
        # Right column: cylinder_labels (0 to 5)
        right_labels = [cylinder_labels[i] for i in range(6)]
        
        all_labels = left_labels + right_labels
        
        # Step 1: Remove pi
        # Format: pi (sqrt(kd))^2 -> (sqrt(kd))^2
        # Just create new MathTex for each
        
        def simplify_step(labels_list, format_func):
            anims = []
            new_labels_list = []
            for i, lbl in enumerate(labels_list):
                # Calculate the number k. 
                # For left labels: index i is k (0 to 5)
                # For right labels: all are 5
                # But wait, right labels are ALL "5d".
                # Left labels are k*d for k=0..5
                
                # However, the user said "simplify... for both columns".
                # The right column is constant 5d.
                
                # Let's handle left and right separately inside the loop or pass k
                pass
            return anims
            
        # Let's do it explicitly for clarity
        
        # 1. Remove PI
        new_left_1 = []
        new_right_1 = []
        anims_1 = []
        
        for k in range(6):
            # Left: (sqrt(kd))^2
            tex = r"(\sqrt{" + f"{k}d" + r"})^2"
            new_lbl = MathTex(tex, color=YELLOW).scale(0.6)
            new_lbl.move_to(left_labels[k])
            # Use ReplacementTransform to properly remove old and add new
            anims_1.append(ReplacementTransform(left_labels[k], new_lbl))
            new_left_1.append(new_lbl)
            
            # Right: (sqrt(5d))^2
            tex_r = r"(\sqrt{5d})^2"
            new_lbl_r = MathTex(tex_r, color=YELLOW).scale(0.6)
            new_lbl_r.move_to(right_labels[k])
            anims_1.append(ReplacementTransform(right_labels[k], new_lbl_r))
            new_right_1.append(new_lbl_r)
            
        self.play(*anims_1, run_time=1.5)
        self.wait(0.5)
        
        # Update references
        left_labels = new_left_1
        right_labels = new_right_1
        
        # 2. Remove Sqrt and Square
        # (sqrt(kd))^2 -> kd
        new_left_2 = []
        new_right_2 = []
        anims_2 = []
        
        for k in range(6):
            # Left: kd
            tex = f"{k}d"
            new_lbl = MathTex(tex, color=YELLOW).scale(0.6)
            new_lbl.move_to(left_labels[k])
            anims_2.append(ReplacementTransform(left_labels[k], new_lbl))
            new_left_2.append(new_lbl)
            
            # Right: 5d
            tex_r = "5d"
            new_lbl_r = MathTex(tex_r, color=YELLOW).scale(0.6)
            new_lbl_r.move_to(right_labels[k])
            anims_2.append(ReplacementTransform(right_labels[k], new_lbl_r))
            new_right_2.append(new_lbl_r)
            
        self.play(*anims_2, run_time=1.5)
        self.wait(0.5)
        
        # Update references
        left_labels = new_left_2
        right_labels = new_right_2
        
        # 3. Remove d
        # kd -> k
        new_left_3 = []
        new_right_3 = []
        anims_3 = []
        
        for k in range(6):
            # Left: k
            tex = f"{k}"
            new_lbl = MathTex(tex, color=YELLOW).scale(0.6)
            new_lbl.move_to(left_labels[k])
            anims_3.append(ReplacementTransform(left_labels[k], new_lbl))
            new_left_3.append(new_lbl)
            
            # Right: 5
            tex_r = "5"
            new_lbl_r = MathTex(tex_r, color=YELLOW).scale(0.6)
            new_lbl_r.move_to(right_labels[k])
            anims_3.append(ReplacementTransform(right_labels[k], new_lbl_r))
            new_right_3.append(new_lbl_r)
            
        self.play(*anims_3, run_time=1.5)
        
        # Update references to the latest labels (integers 0..5 and 5..5)
        left_labels = new_left_3
        right_labels = new_right_3
        
        self.wait(1)
        
        # ==========================================
        # Phase 7: Summation & Generalization
        # ==========================================
        
        # 1. Add + signs between numbers in each column
        plus_signs = VGroup()
        
        # Left column gaps (0 to 5 -> 5 gaps)
        for i in range(5):
            # Between i and i+1
            p = MathTex("+", color=YELLOW).scale(0.6)
            # Position halfway between
            top = left_labels[i]
            bottom = left_labels[i+1]
            p.move_to((top.get_center() + bottom.get_center()) / 2)
            plus_signs.add(p)
            
        # Right column gaps
        for i in range(5):
            p = MathTex("+", color=YELLOW).scale(0.6)
            top = right_labels[i]
            bottom = right_labels[i+1]
            p.move_to((top.get_center() + bottom.get_center()) / 2)
            plus_signs.add(p)
            
        self.play(Write(plus_signs), run_time=1.0)
        
        # 2. Add = 1/2 in center
        # Columns are at x=-4 and x=-1 (approx). Center is x=0.
        eq_half = MathTex(r"= \frac{1}{2}", color=YELLOW).scale(1.5)
        # Position is controlled here:
        eq_half.move_to([0, 0.5, 0]) 
        
        self.play(Write(eq_half))
        self.wait(1)
        
        # 3. Transform to Generalization Text
        # "项数 A = 6"
        # "固定最大项 m"
        # "间隔 d = 5/m"
        
        # Use Text for Chinese and MathTex for math
        # Group 1: Term count
        t1_text = Text("项数", font_size=24, color=WHITE)
        t1_math = MathTex("A = 6", color=YELLOW)
        g1 = VGroup(t1_text, t1_math).arrange(RIGHT)
        
        # Group 2: Max term
        t2_text = Text("固定最大项", font_size=24, color=WHITE)
        t2_math = MathTex("m", color=YELLOW)
        g2 = VGroup(t2_text, t2_math).arrange(RIGHT)
        
        # Group 3: Interval
        t3_text = Text("间隔", font_size=24, color=WHITE)
        t3_math = MathTex(r"d = \frac{5}{m}", color=YELLOW)
        g3 = VGroup(t3_text, t3_math).arrange(RIGHT)
        
        # Arrange vertically in center top
        final_text_group = VGroup(g1, g2, g3).arrange(DOWN, buff=0.5)
        final_text_group.move_to([0, 1, 0])
        
        # Group everything to transform
        # left_labels, right_labels, plus_signs, eq_half
        # Note: left_labels and right_labels now correctly point to new_left_3/new_right_3
        sources = VGroup(
            *left_labels,
            *right_labels,
            plus_signs,
            eq_half
        )
        
        self.play(
            ReplacementTransform(sources, final_text_group),
            run_time=2.0
        )
        
        self.wait(1)
        
        # ==========================================
        # Phase 8: Limit Process (Infinity)
        # ==========================================
        
        # 1. Clean up axis labels and circle
        # label_0d and labels (1d-5d) are still on screen?
        # Note: label_0d was part of label_group in Phase 1 but we added label_0d_sq in Phase 5.
        # The original axis labels 1d-5d were transformed into root_labels in Phase 2?
        # Let's check:
        # Phase 2: TransformFromCopy(old_label, new_label) - old labels remained?
        # Yes, TransformFromCopy leaves original.
        # So label_0d and labels[0..4] (which are 1d..5d) are likely still there.
        # Also dynamic_line and circle are there.
        
        cleanup_group = VGroup(
            label_0d,
            *labels, # 1d to 5d
            circle,
            dynamic_line,
            sqrt_curve,
            horizontal_lines
        )
        
        self.play(FadeOut(cleanup_group), run_time=1.0)
        
        # 2. Refine Slices (Doubling Strategy)
        # We have A=6 (0 to 5).
        # Sequence: 12, 24, 48, 96, Infinity
        
        # Function to generate slices for a given count N (0 to N-1)
        # Height range is y_start to y_start - 5*d_unit. Total height H = 5*d_unit.
        # Current d_unit = 1.0. Total H = 5.0.
        # Top y = 3.0. Bottom y = -2.0.
        
        # Current state: 
        # Paraboloid slices (left): slices (VGroup)
        # Cylinder slices (right): cylinder_slices (VGroup)
        
        # We need to replace these with denser versions.
        
        # Text updaters
        # A values: 6 -> 12 -> 24 -> 48 -> 96 -> Infinity
        # d values: 5/m -> 11/m -> 23/m -> 47/m -> 95/m -> Infinity/m ? 
        # Wait, d is interval. If A increases, d decreases.
        # User said: "间隔d同步改变【11/m，23/m，47/m，95/m，最后也是无穷/m】"
        # This seems to be the NUMERATOR of the last term or something?
        # Or maybe the user means "A-1" / m?
        # If A=6, terms are 0..5. Max is 5. d = 5/m implies max term index * d = m? 5d=m?
        # If A=12, terms 0..11. Max 11.
        # If user wrote "11/m", they might mean the max term index.
        # But the label is "d = ...". 
        # Usually d = m / (A-1). 
        # If A=6, d = m/5. User wrote d=5/m? Maybe user meant 5/m is the value of d?
        # Or maybe "5d = m" so d = m/5.
        # Let's follow user's sequence for the text.
        # User sequence for d text: "11/m", "23/m", "47/m", "95/m", "Infinity/m"
        # Note: These look like (A-1). 
        # So if A=12, text is 11/m.
        # If A=24, text is 23/m.
        # It seems user wants to show the max index?
        # But the label says "间隔d =" (Interval d =).
        # Interval d should be SMALLER as A increases.
        # 11/m is larger than 5/m? No, if m is large...
        # Let's just blindly follow the text instruction for the "d=" part, 
        # even if mathematically it looks like "Max Term Index / m".
        # Wait, if d = 1/m * something?
        # User input: "间隔d同步改变【11/m，23/m，47/m，95/m，最后也是无穷/m】"
        # I will display exactly what is asked.
        
        steps = [12, 24, 48, 96]
        d_texts = ["11/m", "23/m", "47/m", "95/m"]
        
        # Helper to create paraboloid slices
        def create_paraboloid_slices(n_slices):
            # Total height H = 5.0
            # y range: [3.0, -2.0]
            # y_i = 3.0 - i * (5.0 / (n_slices - 1))
            # But we want to match the shape y = 3 - x^2/C ?
            # Originally: x = sqrt(i) * d_unit. y = 3 - i * d_unit.
            # So y = 3 - (x/d_unit)^2 * d_unit = 3 - x^2/1 = 3 - x^2.
            # Radius x = sqrt(3 - y).
            
            # We want N slices. Top is 0 radius. Bottom is max radius.
            # We distribute them evenly from top to bottom.
            new_group = VGroup()
            dh = 5.0 / (n_slices - 1)
            
            for i in range(n_slices):
                y = 3.0 - i * dh
                # Radius x = sqrt(i * dh) ? 
                # Original: i=0..5, d=1. radius=sqrt(i). y=3-i.
                # Now: i=0..N-1. Total drop 5.
                # Current drop D = i * dh.
                # Radius = sqrt(D).
                radius = np.sqrt(i * dh)
                
                # Create disk
                disk = Circle(radius=radius, color=BLUE_E, fill_opacity=0.5, stroke_width=1, stroke_color=BLUE)
                disk.rotate(90*DEGREES, axis=X_AXIS)
                # Shifted left by 4 in Phase 4/5
                disk.move_to(np.array([-4, y, 0]))
                new_group.add(disk)
            return new_group

        # Helper to create cylinder slices
        def create_cylinder_slices(n_slices):
            # Total height H = 5.0
            # Radius is constant = sqrt(5) approx 2.236
            # Same vertical distribution
            new_group = VGroup()
            dh = 5.0 / (n_slices - 1)
            max_radius = np.sqrt(5.0)
            
            for i in range(n_slices):
                y = 3.0 - i * dh
                disk = Circle(radius=max_radius, color=BLUE_E, fill_opacity=0.5, stroke_width=1, stroke_color=BLUE)
                disk.rotate(90*DEGREES, axis=X_AXIS)
                # Cylinder x = 4.0 (matched to Phase 4)
                disk.move_to(np.array([4.0, y, 0]))
                new_group.add(disk)
            return new_group
            
        current_paraboloid = slices
        current_cylinder = cylinder_slices
        
        # Iterate through steps
        for step_val, d_text_val in zip(steps, d_texts):
            # Update Text
            new_A = MathTex(f"A = {step_val}", color=YELLOW)
            # User requested fraction: \frac{11}{m}
            new_d = MathTex(r"d = \frac{" + str(step_val-1) + r"}{m}", color=YELLOW)
            
            # Position them
            new_A.move_to(t1_math)
            new_d.move_to(t3_math)
            
            # Generate new slices
            new_para = create_paraboloid_slices(step_val)
            new_cyl = create_cylinder_slices(step_val)
            
            self.play(
                ReplacementTransform(t1_math, new_A),
                ReplacementTransform(t3_math, new_d),
                ReplacementTransform(current_paraboloid, new_para),
                ReplacementTransform(current_cylinder, new_cyl),
                run_time=1.0
            )
            
            current_paraboloid = new_para
            current_cylinder = new_cyl
            t1_math = new_A
            t3_math = new_d
            
        # Final Step: Infinity (Smooth Surface)
        new_A_inf = MathTex(r"A = \infty", color=YELLOW)
        new_d_inf = MathTex(r"d = \frac{\infty}{m}", color=YELLOW) # As requested
        new_A_inf.move_to(t1_math)
        new_d_inf.move_to(t3_math)
        
        # Create Smooth Surfaces
        # Paraboloid: ParametricSurface
        # x = sqrt(u) * cos(v)
        # y = 3 - u
        # z = sqrt(u) * sin(v)
        # u in [0, 5], v in [0, TAU]
        
        paraboloid_surface = Surface(
            lambda u, v: np.array([
                u * np.cos(v) - 4, # u is radius now
                3 - u**2,          # y = 3 - r^2
                u * np.sin(v)
            ]),
            u_range=[0, np.sqrt(5)],
            v_range=[0, TAU],
            checkerboard_colors=[BLUE_D, BLUE_E],
            resolution=(20, 20),
            fill_opacity=0.8
        )
        
        # Cylinder Surface
        # Radius sqrt(5)
        cylinder_surface = Surface(
            lambda u, v: np.array([
                np.sqrt(5) * np.cos(v) + 4, # Shift x by 4 (matched to Phase 4)
                3 - u,
                np.sqrt(5) * np.sin(v)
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
            ReplacementTransform(current_paraboloid, paraboloid_surface),
            ReplacementTransform(current_cylinder, cylinder_surface),
            run_time=2.0
        )
        
        self.wait(1)
        
        # Final Text Transformation: Center text -> = 1/2
        # Collect all text parts
        # t1_text, t2_text, t2_math, t3_text are original
        # new_A_inf and new_d_inf replaced t1_math and t3_math
        
        text_group_final = VGroup(
            t1_text, new_A_inf,
            t2_text, t2_math,
            t3_text, new_d_inf
        )
        
        final_result = MathTex(r"= \frac{1}{2}", color=YELLOW).scale(1.5)
        final_result.move_to([0, 1, 0])
        
        self.play(
            ReplacementTransform(text_group_final, final_result),
            run_time=1.5
        )
        
        self.wait(2)

