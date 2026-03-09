from manim import *

class ExtendedFractionAnimation(Scene):
    def construct(self):
        # ==========================================
        # Part 1: Formula Setup
        # ==========================================
        
        # 1. Create objects
        numerator = MathTex(r"0 + 1 + 4 + 9 + \cdots + ", r"n^2")
        numerator[0].set_color(WHITE)
        numerator[1].set_color(BLUE)
        
        denom_parts = []
        for _ in range(4):
            denom_parts.append(MathTex("n^2", color=BLUE))
            denom_parts.append(MathTex("+", color=WHITE))
        denom_parts.append(MathTex(r"\cdots", color=WHITE))
        denom_parts.append(MathTex("+", color=WHITE))
        denom_parts.append(MathTex("n^2", color=BLUE))
        
        denominator = VGroup(*denom_parts).arrange(RIGHT, buff=0.1)
        
        denom_ns = VGroup(*[denom_parts[i] for i in [0, 2, 4, 6, 10]])
        denom_others = VGroup(*[denom_parts[i] for i in [1, 3, 5, 7, 8, 9]])
        
        fraction_line = Line(LEFT, RIGHT)
        equals_sign = MathTex("=")
        
        ans_main = MathTex(r"\frac{1}{3}", color=YELLOW)
        ans_plus = MathTex("+", color=WHITE)
        ans_term = MathTex(r"\frac{1}{6n}", color=WHITE)
        
        # Increased spacing initially to accommodate expansion
        # buff=0.3 between + and 1/6n
        answer = VGroup(ans_main, ans_plus, ans_term).arrange(RIGHT, buff=0.1)
        # Manually adjust the last term to have more space
        ans_term.next_to(ans_plus, RIGHT, buff=0.35)
        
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

        # --- Step 1: Multiply d on LHS only ---
        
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
            Write(lhs_additions),
            run_time=1.5
        )
        self.wait(0.5)
        
        # --- Step 3: Left side expansion ---
        
        new_numerator_parts = [
            "0d", "+", "1d", "+", "4d", "+", "9d", "+", r"\cdots", "+", "n^2", "d"
        ]
        new_numerator = MathTex(*new_numerator_parts)
        new_numerator.set_color(WHITE)
        new_numerator[-2].set_color(BLUE) # n^2
        
        new_denom_parts = [
            "n^2", "d", "+", "n^2", "d", "+", "n^2", "d", "+", "n^2", "d", "+", r"\cdots", "+", "n^2", "d"
        ]
        new_denominator = MathTex(*new_denom_parts)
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
        
        last_term = VGroup(new_numerator[10], new_numerator[11])
        small_box = SurroundingRectangle(last_term, color=YELLOW, buff=0.05)
        
        self.play(Create(small_box))
        self.wait(1)
        
        final_numerator = MathTex("0d", "+", "1d", "+", "4d", "+", "9d", "+", r"\cdots", "+", "m")
        final_numerator.set_color(WHITE)
        final_numerator[-1].set_color(BLUE)
        final_numerator.move_to(new_numerator)
        
        final_denominator = MathTex("m", "+", "m", "+", "m", "+", "m", "+", r"\cdots", "+", "m")
        for i in [0, 2, 4, 6, 10]: final_denominator[i].set_color(BLUE)
        for i in [1, 3, 5, 7, 8, 9]: final_denominator[i].set_color(WHITE)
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
        
        self.play(FadeOut(legend_group), run_time=1)
        
        full_formula = VGroup(final_numerator, new_fraction_line, final_denominator, equals_sign, answer)
        
        self.play(full_formula.animate.to_edge(UP, buff=0.5).shift(LEFT * 0.5), run_time=1.5)
        self.wait(0.5)
        
        # Geometric Setup
        TOTAL_WIDTH = 3.6
        MAX_HEIGHT = 2.5
        rect_color_left = GREEN
        rect_color_right = ORANGE
        
        scale_h = MAX_HEIGHT / 25.0
        heights = [(i**2) * scale_h for i in range(6)]
        term_indices = [0, 2, 4, 6, 8, 10]
        
        start_x_left = -5.0
        base_y = -1.25
        d_width = 0.6
        
        rects_left = VGroup()
        plus_signs = VGroup(*[final_numerator[i] for i in [1, 3, 5, 7, 9]])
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
        eq_ans_group = VGroup(equals_sign, answer)
        
        # Shift further left as requested (about one number width)
        # Previous was RIGHT * 0.1. 
        # A "number width" is roughly 0.3 - 0.5 units.
        # Let's try LEFT * 0.3
        
        self.play(
            eq_ans_group.animate.move_to(LEFT * 0.1),
            FadeOut(new_fraction_line),
            run_time=1.5
        )
        
        # Right: Cylinder
        start_x_right = 1.75
        rects_right = VGroup()
        denom_plus = VGroup(*[final_denominator[i] for i in [1, 3, 5, 7, 9]])
        self.play(FadeOut(denom_plus), run_time=0.5)
        
        denom_indices_map = [0, 2, 4, 6, 8, 10]
        for i, idx in enumerate(denom_indices_map):
            h = MAX_HEIGHT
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
        n_values = [11, 23, 47, 95] 
        
        current_rects_left = rects_left
        current_rects_right = rects_right
        
        new_term_val = MathTex(r"\frac{1}{6 \cdot 5}", color=WHITE)
        # Keep the spacing logic consistent: next to plus with buffer
        new_term_val.next_to(ans_plus, RIGHT, buff=0.35)
        
        self.play(Transform(ans_term, new_term_val))
        self.wait(0.5)
        
        for i, N in enumerate(subdivisions):
            n_val = n_values[i]
            
            new_width = TOTAL_WIDTH / N
            new_group_left = VGroup()
            new_group_right = VGroup()
            
            for k in range(N):
                x_norm = k / (N - 1)
                h = (x_norm ** 2) * MAX_HEIGHT
                
                if h < 0.02: rect_h, stroke_w = 0.02, 0
                else: rect_h, stroke_w = h, 0.5
                
                rect = Rectangle(width=new_width, height=rect_h, color=rect_color_left, fill_opacity=0.8)
                rect.set_stroke(color=WHITE, width=stroke_w)
                target_x = start_x_left + k * new_width + new_width / 2
                target_y = base_y + rect_h / 2
                rect.move_to([target_x, target_y, 0])
                new_group_left.add(rect)
                
            for k in range(N):
                rect = Rectangle(width=new_width, height=MAX_HEIGHT, color=rect_color_right, fill_opacity=0.8)
                rect.set_stroke(color=WHITE, width=0.5)
                target_x = start_x_right + k * new_width + new_width / 2
                target_y = base_y + MAX_HEIGHT / 2
                rect.move_to([target_x, target_y, 0])
                new_group_right.add(rect)
            
            next_term_str = r"\frac{1}{6 \cdot " + str(n_val) + "}"
            next_term_val = MathTex(next_term_str, color=WHITE)
            next_term_val.next_to(ans_plus, RIGHT, buff=0.35)
            
            self.play(
                ReplacementTransform(current_rects_left, new_group_left),
                ReplacementTransform(current_rects_right, new_group_right),
                Transform(ans_term, next_term_val),
                run_time=1.0
            )
            
            current_rects_left = new_group_left
            current_rects_right = new_group_right
            self.wait(0.5)
            
        # ==========================================
        # Part 5: Smooth Shapes & Final Answer
        # ==========================================
        
        points = [[start_x_left, base_y, 0]]
        for i in range(101):
            t = i / 100
            x = start_x_left + t * TOTAL_WIDTH
            y = base_y + (t**2) * MAX_HEIGHT
            points.append([x, y, 0])
        points.append([start_x_left + TOTAL_WIDTH, base_y, 0])
        
        smooth_parabola = Polygon(*points, color=rect_color_left, fill_opacity=0.8, stroke_width=0)
        smooth_rect = Rectangle(width=TOTAL_WIDTH, height=MAX_HEIGHT, color=rect_color_right, fill_opacity=0.8, stroke_width=0)
        smooth_rect.move_to([start_x_right + TOTAL_WIDTH/2, base_y + MAX_HEIGHT/2, 0])
        
        # Final answer: 
        # Fade out + and 1/6n.
        # Move = and 1/3 TOGETHER to center.
        # Use same target: LEFT * 0.3
        
        final_group = VGroup(equals_sign, ans_main)
        
        self.play(
            ReplacementTransform(current_rects_left, smooth_parabola),
            ReplacementTransform(current_rects_right, smooth_rect),
            FadeOut(ans_plus),
            FadeOut(ans_term),
            final_group.animate.move_to(LEFT * 0.1),
            run_time=1.5
        )
        
        self.wait(2)
