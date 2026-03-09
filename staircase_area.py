from manim import *

class StaircaseArea(MovingCameraScene):
    def construct(self):
        self.camera.background_color = "#16161d"
        # Configuration
        total_length = 4.0
        total_height = 3.0
        num_steps = 400
        
        # Calculate dimensions
        step_width = total_length / num_steps  # d
        # The triangle slope is height/length = 3/4 = 0.75
        slope = total_height / total_length
        # Step height unit 's'. 
        # Height of step i (0-indexed) is i * s.
        # This corresponds to the height of the line y = slope * x at x = i * d
        # h_i = slope * (i * d) = (slope * d) * i
        # So s = slope * d = 0.75 * 0.04 = 0.03
        s = slope * step_width
        
        # Create the steps
        steps = VGroup()
        
        for i in range(num_steps):
            # Height of the current step
            h = i * s
            
            # Create the rectangle
            # We use a tiny height for 0 to avoid potential issues, 
            # though Manim handles 0 height rectangles (as flat polygons).
            rect_height = h if h > 0 else 1e-8
            
            rect = Rectangle(
                width=step_width,
                height=rect_height,
                stroke_width=0.04,
                stroke_color=WHITE,
                fill_color=WHITE,
                fill_opacity=1.0
            )
            
            # Position the rectangle
            # We align it so its bottom-left is at the correct position relative to the start.
            # Local x position: i * step_width
            # Local y position: 0 (baseline)
            # Since Rectangle is centered, we move it:
            # x_center = local_x + width/2
            # y_center = local_y + height/2
            
            rect.move_to(np.array([
                i * step_width + step_width / 2,
                rect_height / 2,
                0
            ]))
            
            steps.add(rect)
            
        # Center the whole staircase on the screen
        steps.move_to(ORIGIN)
        
        self.add(steps)
        
        # Zoom in to the 5th step top
        # Target the 5th step (index 4)
        target_step = steps[4]
        target_center = target_step.get_top()
        
        # We target a small frame width to make steps clearly visible.
        target_frame_width = 0.2
        
        self.play(
            self.camera.frame.animate.move_to(target_center).set(width=target_frame_width),
            run_time=4,
            rate_func=smooth
        )
        
        # Fade out fill
        self.play(
            steps.animate.set_fill(opacity=0),
            run_time=1
        )
        
        # Fade out steps after the 9th one (index 9 onwards)
        self.play(
            FadeOut(steps[9:]),
            run_time=1
        )
        
        # Create labels for the first 9 steps (indices 0 to 8)
        labels = VGroup()
        for i in range(9):
            step = steps[i]
            
            # Width label "d"
            d_label = MathTex("d").set_color(WHITE)
            d_label.set_width(step_width * 0.5)
            d_label.next_to(step, DOWN, buff=step_width*0.4)
            labels.add(d_label)
            
            # Height label "is"
            h_label = MathTex(f"{i}s").set_color(WHITE)
            h_label.set_height(step_width * 0.8)
            h_label.next_to(step, UP, buff=step_width*0.4)
            labels.add(h_label)
            
        self.play(Write(labels), run_time=2)
        
        # Zoom out slightly, still centered around 5th step (index 4)
        # We increase the frame width to see more context
        target_frame_width_out = 0.3  # Increased from 0.2
        
        self.play(
            self.camera.frame.animate.set(width=target_frame_width_out),
            run_time=2,
            rate_func=smooth
        )
        
        # Transform labels into equation at the top
        # Construct the target equation: 0sd + 1sd + ... + 8sd
        equation_parts = []
        for i in range(9):
            part = MathTex(f"{i}sd").set_color(WHITE)
            equation_parts.append(part)
            if i < 8:
                plus = MathTex("+").set_color(WHITE)
                equation_parts.append(plus)
        
        equation_group = VGroup(*equation_parts)
        equation_group.arrange(RIGHT, buff=0.1)
        
        # Scale down equation to fit in the small camera frame
        # The frame width is 0.3. The equation needs to fit within that.
        # We'll set the equation width to be slightly less than frame width.
        equation_group.set_width(target_frame_width_out * 0.9)
        
        # Position at the top of the current camera frame
        # Current camera center is target_center
        # Top edge y = target_center[1] + frame_height/2
        current_frame_height = target_frame_width_out * 9 / 16
        top_y = target_center[1] + current_frame_height / 2
        equation_group.move_to(np.array([target_center[0], top_y - current_frame_height * 0.1, 0]))
        
        # Create animations
        anims = []
        # We have 9 pairs of labels (d, is). The list 'labels' has 18 items: d0, h0, d1, h1, ...
        # We want to transform (h_i, d_i) into the i-th term "is * d"
        # The equation_parts list has: term0, +, term1, +, ..., term8
        # Indices in equation_parts for terms: 0, 2, 4, ... 16
        
        for i in range(9):
            # Source labels
            d_label = labels[2*i]
            h_label = labels[2*i + 1]
            
            # Target term
            target_term = equation_parts[2*i]
            
            anims.append(Transform(h_label, target_term))
            anims.append(Transform(d_label, target_term))
            
        # Add animations for the plus signs (fade in)
        plus_signs = VGroup(*[equation_parts[j] for j in range(1, len(equation_parts), 2)])
        anims.append(FadeIn(plus_signs))
        
        self.play(*anims, run_time=3)
        
        # Animate steps growing to match the 9th step (index 8)
        # The 9th step height is 8s
        target_height = steps[8].height
        
        step_anims = []
        for i in range(8):
            step = steps[i]
            # Animate height change
            # We want to stretch it vertically, keeping the bottom fixed
            # The current height is i*s (or small if i=0)
            # Target height is 8*s
            step_anims.append(
                step.animate.stretch_to_fit_height(target_height, about_edge=DOWN)
            )
            
        self.play(*step_anims, run_time=2, rate_func=smooth)
        
        # Show 8s on the right of the 9th step and d below it
        last_step = steps[8]
        
        h_label_last = MathTex("8s").set_color(WHITE)
        h_label_last.set_height(step_width * 0.8)
        h_label_last.next_to(last_step, RIGHT, buff=step_width*0.4)
        
        d_label_last = MathTex("d").set_color(WHITE)
        d_label_last.set_width(step_width * 0.5)
        d_label_last.next_to(last_step, DOWN, buff=step_width*0.4)
        
        self.play(Write(h_label_last), Write(d_label_last))
        
        fraction_line_width = 0.045 
        fraction_gap = target_frame_width_out * 0.01
        fraction_line = Line(LEFT, RIGHT).set_color(WHITE)
        fraction_line.set_width(equation_group.width)
        fraction_line.set_stroke(width=fraction_line_width)
        fraction_line.next_to(equation_group, DOWN, buff=fraction_gap)
        
        self.play(Create(fraction_line), run_time=1)
        
        # Move 8s and d to form 9 * 8sd in denominator
        # We want to split it into 9 parts of 8sd added together
        # 8sd + 8sd + ... + 8sd (9 times)
        sum_8sd_parts = []
        for i in range(9):
            part = MathTex("8sd").set_color(WHITE)
            sum_8sd_parts.append(part)
            if i < 8:
                plus = MathTex("+").set_color(WHITE)
                sum_8sd_parts.append(plus)
        
        sum_8sd_group = VGroup(*sum_8sd_parts)
        sum_8sd_group.arrange(RIGHT, buff=0.1)
        
        # Scale and position
        # Make it fit width of numerator
        sum_8sd_group.set_width(equation_group.width)
        sum_8sd_group.next_to(fraction_line, DOWN, buff=fraction_gap)
        
        denominator_group = VGroup(h_label_last, d_label_last)
        self.play(
            Transform(denominator_group, sum_8sd_group),
            run_time=2
        )
        
        # Eliminate 'sd' from all terms
        # Current state:
        # Numerator: equation_group (contains 0sd + 1sd + ... + 8sd)
        # Denominator: sum_8sd_group (contains 8sd + 8sd + ... + 8sd)
        # Note: h_label_last and d_label_last are now sum_8sd_group (via Transform)
        
        # We'll create new expressions without 'sd'
        
        # New Numerator: 0 + 1 + ... + 8
        num_parts_new = []
        for i in range(9):
            part = MathTex(f"{i}").set_color(WHITE)
            num_parts_new.append(part)
            if i < 8:
                plus = MathTex("+").set_color(WHITE)
                num_parts_new.append(plus)
        
        num_group_new = VGroup(*num_parts_new)
        num_group_new.arrange(RIGHT, buff=0.1)
        
        # New Denominator: 8 + 8 + ... + 8
        den_parts_new = []
        for i in range(9):
            part = MathTex("8").set_color(WHITE)
            den_parts_new.append(part)
            if i < 8:
                plus = MathTex("+").set_color(WHITE)
                den_parts_new.append(plus)
                
        den_group_new = VGroup(*den_parts_new)
        den_group_new.arrange(RIGHT, buff=0.1)
        
        # Calculate new width (shorter)
        # We'll scale them to match height/font size of original but allow width to shrink
        # Or just match scale factor.
        # Let's match the height of '8' to '8sd' roughly, or just arrange and center.
        
        # Group them to position together
        fraction_group = VGroup(num_group_new, den_group_new)
        fraction_group.arrange(DOWN, buff=target_frame_width_out * 0.1) # Initial spacing, will be fixed by fraction line
        
        # Scale down to reasonable size - maybe keeping font size similar
        # Let's check scale of original equation
        scale_factor = equation_group[0].height / MathTex("0sd").height
        fraction_group.scale(scale_factor) # Apply similar scale
        
        # Position fraction line
        fraction_line_new = Line(LEFT, RIGHT).set_color(WHITE)
        fraction_line_new.set_width(max(num_group_new.width, den_group_new.width))
        fraction_line_new.set_stroke(width=fraction_line_width)
        
        # Assemble new fraction
        # Center everything
        center_point = fraction_line.get_center()
        fraction_line_new.move_to(center_point)
        num_group_new.next_to(fraction_line_new, UP, buff=fraction_gap)
        den_group_new.next_to(fraction_line_new, DOWN, buff=fraction_gap)
        
        numerator_display_group = VGroup(*labels, *plus_signs)
        self.play(
            ReplacementTransform(numerator_display_group, num_group_new),
            ReplacementTransform(denominator_group, den_group_new),
            Transform(fraction_line, fraction_line_new),
            run_time=2
        )
        
        # Show = 1/2 on the right
        equals_half_gap = target_frame_width_out * 0.02
        equals_half = MathTex("= \\frac{1}{2}").set_color(WHITE)
        equals_half.scale(scale_factor)
        equals_half.next_to(fraction_line_new, RIGHT, buff=equals_half_gap)
        
        self.play(Write(equals_half), run_time=1)
        
        self.wait()
        
        self.wait()
