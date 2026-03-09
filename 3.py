from manim import *

class ExtendedFractionAnimation(Scene):
    def construct(self):
        # ==========================================
        # Part 1: Formula Setup
        # ==========================================
        
        # 1. Create objects
        # Numerator: 0 + 1 + 4 + 9 + ... + n^2
        numerator = MathTex(r"0 + 1 + 4 + 9 + \cdots + ", r"n^2")
        numerator[0].set_color(WHITE)
        numerator[1].set_color(BLUE)
        
        # Denominator: n^2 + n^2 + ... + n^2
        # We use VGroup for precise control like in 1.2.py
        denom_parts = []
        # 4 terms + ... + 1 term
        for _ in range(4):
            denom_parts.append(MathTex("n^2", color=BLUE))
            denom_parts.append(MathTex("+", color=WHITE))
        denom_parts.append(MathTex(r"\cdots", color=WHITE))
        denom_parts.append(MathTex("+", color=WHITE))
        denom_parts.append(MathTex("n^2", color=BLUE))
        
        denominator = VGroup(*denom_parts).arrange(RIGHT, buff=0.1)
        
        # Extract groups
        # Indices for n^2: 0, 2, 4, 6, 10
        # Indices for others: 1, 3, 5, 7, 8, 9
        denom_ns = VGroup(*[denom_parts[i] for i in [0, 2, 4, 6, 10]])
        denom_others = VGroup(*[denom_parts[i] for i in [1, 3, 5, 7, 8, 9]])
        
        fraction_line = Line(LEFT, RIGHT)
        equals_sign = MathTex("=")
        
        # Answer: 1/3
        ans_num = MathTex("1", color=YELLOW)
        ans_denom = MathTex("3", color=YELLOW)
        ans_line = Line(LEFT, RIGHT, color=YELLOW).match_width(ans_num).scale(1.2)
        answer = VGroup(ans_num, ans_line, ans_denom).arrange(DOWN, buff=0.1)
        
        # 2. Layout
        numerator.move_to(UP * 0.8)
        fraction_line.match_width(numerator).scale(1.1)
        fraction_line.next_to(numerator, DOWN, buff=0.2)
        denominator.next_to(fraction_line, DOWN, buff=0.2)
        equals_sign.next_to(fraction_line, RIGHT, buff=0.4)
        answer.next_to(equals_sign, RIGHT, buff=0.2)
        
        full_group = VGroup(numerator, fraction_line, denominator, equals_sign, answer)
        full_group.move_to(ORIGIN)
        
        # 3. Execute Part 1
        self.play(Write(numerator[0]), run_time=1.5)
        self.wait(0.5)
        self.play(Write(numerator[1]), run_time=0.5)
        self.wait(0.5)
        
        animations = [TransformFromCopy(numerator[1], target_n) for target_n in denom_ns]
        self.play(*animations, run_time=2, lag_ratio=0.1)
        self.wait(0.5)
        
        self.play(Write(denom_others), run_time=1)
        self.wait(0.5)
        
        self.play(Create(fraction_line), Write(equals_sign), Write(answer), run_time=1.5)
        self.wait(1)

        # ==========================================
        # Part 2: Multiply by d and Expand
        # ==========================================

        # --- Step 0: Make space ---
        self.play(
            VGroup(equals_sign, answer).animate.shift(RIGHT * 0.6),
            run_time=1
        )

        # --- Step 1: Multiply d on both sides ---
        
        # Right side: d
        d_top = MathTex("d").set_color(WHITE).next_to(answer[0], RIGHT, buff=0.1)
        d_bottom = MathTex("d").set_color(WHITE).next_to(answer[2], RIGHT, buff=0.1)
        
        # Left side: parens and d
        top_parens = MathTex("(", ")").match_height(numerator).scale(1.1)
        top_parens[0].next_to(numerator, LEFT, buff=0.1)
        top_parens[1].next_to(numerator, RIGHT, buff=0.1)
        top_d = MathTex("d").next_to(top_parens[1], RIGHT, buff=0.1)
        
        bottom_parens = MathTex("(", ")").match_height(denominator).scale(1.1)
        bottom_parens[0].next_to(denominator, LEFT, buff=0.1)
        bottom_parens[1].next_to(denominator, RIGHT, buff=0.1)
        bottom_d = MathTex("d").next_to(bottom_parens[1], RIGHT, buff=0.1)
        
        lhs_additions = VGroup(top_parens, top_d, bottom_parens, bottom_d)
        
        self.play(
            Write(d_top),
            Write(d_bottom),
            Write(lhs_additions),
            run_time=1.5
        )
        self.wait(0.5)
        
        # --- Step 2: Right side d cancellation ---
        
        meet_point = answer[1].get_center() 
        self.play(
            d_top.animate.move_to(meet_point),
            d_bottom.animate.move_to(meet_point),
            run_time=0.5
        )
        
        self.play(
            FadeOut(d_top),
            FadeOut(d_bottom),
            Flash(meet_point, color=YELLOW, line_length=0.4, num_lines=10, flash_radius=0.1),
            run_time=0.5
        )
        self.wait(0.5)
        
        # --- Step 3: Left side expansion ---
        
        # New Numerator: 0d + 1d + 4d + 9d + ... + n^2 d
        # We'll construct this granularly
        new_numerator_parts = [
            "0d", "+", "1d", "+", "4d", "+", "9d", "+", r"\cdots", "+", "n^2", "d"
        ]
        new_numerator = MathTex(*new_numerator_parts)
        new_numerator.set_color(WHITE)
        new_numerator[-2].set_color(BLUE) # n^2 is index 10
        
        # New Denominator: n^2 d + ... + n^2 d
        # n^2, d, +, n^2, d, ...
        # Similar structure to before but with d
        new_denom_parts = [
            "n^2", "d", "+", 
            "n^2", "d", "+", 
            "n^2", "d", "+", 
            "n^2", "d", "+", 
            r"\cdots", "+", 
            "n^2", "d"
        ]
        new_denominator = MathTex(*new_denom_parts)
        
        # Colors for new denominator
        new_denominator.set_color_by_tex("n^2", BLUE)
        new_denominator.set_color_by_tex("d", WHITE)
        new_denominator.set_color_by_tex("+", WHITE)
        new_denominator.set_color_by_tex(r"\cdots", WHITE)
        
        new_numerator.move_to(numerator.get_center())
        new_fraction_line = Line(LEFT, RIGHT).match_width(new_numerator).scale(1.1)
        new_fraction_line.move_to(fraction_line.get_center())
        new_denominator.next_to(new_fraction_line, DOWN, buff=0.2)
        
        old_lhs = VGroup(numerator, fraction_line, denominator, lhs_additions)
        new_lhs = VGroup(new_numerator, new_fraction_line, new_denominator)
        
        self.play(
            ReplacementTransform(old_lhs, new_lhs),
            run_time=1.5
        )
        self.wait(1)
        
        # --- Step 4: Legend ---
        
        text_ling = Text("令", font_size=24, color=WHITE)
        text_max = Text("最大项", font_size=24, color=BLUE)
        legend_text = VGroup(text_ling, text_max).arrange(RIGHT, buff=0.05)
        
        legend_eq = MathTex("n^2", "d", "=", "m", font_size=32)
        legend_eq[0].set_color(BLUE)
        legend_eq[1].set_color(WHITE)
        legend_eq[2].set_color(WHITE)
        legend_eq[3].set_color(BLUE)
        
        legend_content = VGroup(legend_text, legend_eq).arrange(RIGHT, buff=0.2)
        legend_box = SurroundingRectangle(legend_content, color=YELLOW, buff=0.2, corner_radius=0.1)
        legend_group = VGroup(legend_box, legend_content)
        legend_group.to_edge(UP, buff=0.5)
        
        self.play(Write(legend_group))
        self.wait(0.5)
        
        # --- Step 5: Replace n^2 d with m ---
        
        # In new_numerator, n^2 is index 10, d is index 11
        last_term = VGroup(new_numerator[10], new_numerator[11])
        small_box = SurroundingRectangle(last_term, color=YELLOW, buff=0.05)
        
        self.play(Create(small_box))
        self.wait(1)
        
        # Final Numerator
        final_num_parts = ["0d", "+", "1d", "+", "4d", "+", "9d", "+", r"\cdots", "+", "m"]
        final_numerator = MathTex(*final_num_parts)
        final_numerator.set_color(WHITE)
        final_numerator[-1].set_color(BLUE) # m
        final_numerator.move_to(new_numerator)
        
        # Final Denominator
        # m + m + ... + m
        final_denom_parts = ["m", "+", "m", "+", "m", "+", "m", "+", r"\cdots", "+", "m"]
        final_denominator = MathTex(*final_denom_parts)
        
        # Colors
        # m indices: 0, 2, 4, 6, 10
        for i in [0, 2, 4, 6, 10]:
            final_denominator[i].set_color(BLUE)
        for i in [1, 3, 5, 7, 8, 9]:
            final_denominator[i].set_color(WHITE)
            
        final_denominator.move_to(new_denominator)
        
        self.play(
            ReplacementTransform(new_numerator, final_numerator),
            ReplacementTransform(new_denominator, final_denominator),
            FadeOut(small_box),
            run_time=1.5
        )
        self.wait(3)

        # ==========================================
        # Part 3: Geometric Interpretation
        # ==========================================
        
        # 1. Remove Legend
        self.play(FadeOut(legend_group), run_time=1)
        
        # 2. Move Formula to Top
        full_formula = VGroup(final_numerator, new_fraction_line, final_denominator, equals_sign, answer)
        self.play(full_formula.animate.to_edge(UP, buff=0.5), run_time=1.5)
        self.wait(0.5)
        
        # 3. Geometric Setup
        
        TOTAL_WIDTH = 3.6
        MAX_HEIGHT = 2.5
        
        rect_color_left = GREEN
        rect_color_right = ORANGE
        
        # Terms: 0, 1, 4, 9, ..., m
        # We visualize this as a curve y = x^2 approximation
        
        # Indices in final_numerator:
        # 0d (0), 1d (2), 4d (4), 9d (6), ... (8), m (10)
        term_indices = [0, 2, 4, 6, 8, 10]
        
        # Relative heights based on x^2
        # Let's assume 6 terms correspond to x=0, 1, 2, 3, 4, 5
        # Heights proportional to 0^2, 1^2, 2^2, 3^2, 4^2, 5^2
        # 0, 1, 4, 9, 16, 25
        # Max height (25) -> MAX_HEIGHT
        
        # Scale factor
        scale_h = MAX_HEIGHT / 25.0
        heights = [ (i**2) * scale_h for i in range(6) ]
        
        # Positions
        start_x_left = -5.0
        base_y = -1.25
        
        d_width = 0.6
        
        rects_left = VGroup()
        
        # Plus signs
        plus_indices = [1, 3, 5, 7, 9]
        plus_signs = VGroup(*[final_numerator[i] for i in plus_indices])
        self.play(FadeOut(plus_signs), run_time=0.5)
        
        for i, idx in enumerate(term_indices):
            h = heights[i]
            
            if h < 0.02:
                rect = Rectangle(width=d_width, height=0.02, color=rect_color_left, fill_opacity=0.8).set_stroke(width=0)
            else:
                rect = Rectangle(width=d_width, height=h, color=rect_color_left, fill_opacity=0.8).set_stroke(color=WHITE, width=1)
            
            target_x = start_x_left + i * d_width
            target_y = base_y + h / 2
            rect.move_to([target_x, target_y, 0])
            rects_left.add(rect)
            
            self.play(ReplacementTransform(final_numerator[idx], rect), run_time=0.5)
            
        # Move equals and answer
        self.play(
            equals_sign.animate.move_to(ORIGIN),
            answer.animate.next_to(ORIGIN, RIGHT, buff=0.2),
            FadeOut(new_fraction_line),
            run_time=1.5
        )
        
        # Right Side: Cylinder (Rectangle in 2D)
        start_x_right = 1.75
        rects_right = VGroup()
        
        denom_indices_map = [0, 2, 4, 6, 8, 10]
        denom_plus_indices = [1, 3, 5, 7, 9]
        denom_plus = VGroup(*[final_denominator[i] for i in denom_plus_indices])
        
        self.play(FadeOut(denom_plus), run_time=0.5)
        
        for i, idx in enumerate(denom_indices_map):
            h = MAX_HEIGHT # m
            rect = Rectangle(width=d_width, height=h, color=rect_color_right, fill_opacity=0.8).set_stroke(color=WHITE, width=1)
            
            target_x = start_x_right + i * d_width
            target_y = base_y + h / 2
            rect.move_to([target_x, target_y, 0])
            rects_right.add(rect)
            
            self.play(ReplacementTransform(final_denominator[idx], rect), run_time=0.5)
            
        self.wait(1)
        
        # ==========================================
        # Part 4: Subdivision Loop
        # ==========================================
        
        subdivisions = [12, 24, 48, 96]
        
        current_rects_left = rects_left
        current_rects_right = rects_right
        
        for N in subdivisions:
            new_width = TOTAL_WIDTH / N
            new_group_left = VGroup()
            new_group_right = VGroup()
            
            # Left: x^2 curve
            # x ranges from 0 to 1 (normalized)
            # height = x^2 * MAX_HEIGHT
            for i in range(N):
                # x coordinate normalized [0, 1]
                x_norm = i / (N - 1)
                h = (x_norm ** 2) * MAX_HEIGHT
                
                if h < 0.02:
                    rect_h = 0.02
                    stroke_w = 0
                else:
                    rect_h = h
                    stroke_w = 0.5
                
                rect = Rectangle(width=new_width, height=rect_h, color=rect_color_left, fill_opacity=0.8)
                rect.set_stroke(color=WHITE, width=stroke_w)
                
                target_x = start_x_left + i * new_width + new_width / 2
                target_y = base_y + rect_h / 2
                rect.move_to([target_x, target_y, 0])
                new_group_left.add(rect)
                
            # Right: Rectangle
            for i in range(N):
                h = MAX_HEIGHT
                rect = Rectangle(width=new_width, height=h, color=rect_color_right, fill_opacity=0.8)
                rect.set_stroke(color=WHITE, width=0.5)
                
                target_x = start_x_right + i * new_width + new_width / 2
                target_y = base_y + h / 2
                rect.move_to([target_x, target_y, 0])
                new_group_right.add(rect)
                
            self.play(
                ReplacementTransform(current_rects_left, new_group_left),
                ReplacementTransform(current_rects_right, new_group_right),
                run_time=1.0
            )
            current_rects_left = new_group_left
            current_rects_right = new_group_right
            self.wait(0.5)
            
        # ==========================================
        # Part 5: Smooth Shapes
        # ==========================================
        
        # Smooth Parabola Shape (Area under x^2)
        # We can approximate this with a Polygon of many points or a FunctionGraph filled
        # Polygon is easier to fill
        
        points = [[start_x_left, base_y, 0]] # Start at bottom-left
        
        num_points = 100
        for i in range(num_points + 1):
            t = i / num_points # 0 to 1
            x = start_x_left + t * TOTAL_WIDTH
            y = base_y + (t**2) * MAX_HEIGHT
            points.append([x, y, 0])
            
        points.append([start_x_left + TOTAL_WIDTH, base_y, 0]) # Bottom-right
        
        smooth_parabola = Polygon(*points, color=rect_color_left, fill_opacity=0.8, stroke_width=0)
        
        # Smooth Rectangle
        smooth_rect = Rectangle(width=TOTAL_WIDTH, height=MAX_HEIGHT, color=rect_color_right, fill_opacity=0.8, stroke_width=0)
        smooth_rect.move_to([start_x_right + TOTAL_WIDTH/2, base_y + MAX_HEIGHT/2, 0])
        
        self.play(
            ReplacementTransform(current_rects_left, smooth_parabola),
            ReplacementTransform(current_rects_right, smooth_rect),
            run_time=1.5
        )
        
        self.wait(2)
