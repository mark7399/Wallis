from manim import *

class BaselProblemScene(Scene):
    def construct(self):
        self.camera.background_color = "#16161d"
        
        # ---------------------------------------------------------
        # 0. Define colors and templates
        # ---------------------------------------------------------
        # User requested all numbers and symbols to be white
        odd_hex = "FFFFFF"
        even_hex = "FFFFFF"
        symbol_hex = "FFFFFF"
        
        my_template = TexTemplate()
        my_template.add_to_preamble(r"\usepackage{xcolor}")
        my_template.add_to_preamble(fr"\definecolor{{oddcolor}}{{HTML}}{{{odd_hex}}}")
        my_template.add_to_preamble(fr"\definecolor{{evencolor}}{{HTML}}{{{even_hex}}}")
        my_template.add_to_preamble(fr"\definecolor{{symbolcolor}}{{HTML}}{{{symbol_hex}}}")
        
        def colored_tex(content, color_name="evencolor"):
            return fr"\textcolor{{{color_name}}}{{{content}}}"

        # ---------------------------------------------------------
        # 1. Formula Display
        # ---------------------------------------------------------
        # Formula: Limit Sum 1/n^2 = pi^2/6
        
        # Part 1: Limit notation? Or just the sum?
        # User prompt: lim n->inf 1/1^2 + ...
        # Let's show the expanded sum first.
        
        def create_term(n, show_plus=True):
            # 1 / n^2
            # Numerator is always 1 (odd)
            # Denominator is n^2. n can be odd or even.
            
            numer_str = colored_tex("1", "oddcolor")
            
            # Decide color for n based on parity
            denom_color = "evencolor" if n % 2 == 0 else "oddcolor"
            base_str = colored_tex(str(n), denom_color)
            exp_str = colored_tex("2", "evencolor") # Power 2 is even
            
            # n^2
            denom_str = fr"{base_str}^{{{exp_str}}}"
            
            frac = fr"\frac{{{numer_str}}}{{{denom_str}}}"
            
            if show_plus:
                plus = colored_tex("+", "symbolcolor")
                tex_str = fr"{plus} {frac}"
            else:
                tex_str = frac
            return MathTex(tex_str, tex_template=my_template).scale(1.2)

        # Create terms 1 to 6
        term1 = create_term(1, show_plus=False)
        term2 = create_term(2, show_plus=True)
        term3 = create_term(3, show_plus=True)
        term4 = create_term(4, show_plus=True)
        term5 = create_term(5, show_plus=True)
        term6 = create_term(6, show_plus=True)
        
        # Ellipsis
        plus_sym = colored_tex("+", "symbolcolor")
        dots_sym = colored_tex(r"\cdots", "symbolcolor")
        term_dots = MathTex(fr"{plus_sym} {dots_sym}", tex_template=my_template).scale(1.2)
        
        # Equation
        eq_sym = MathTex(r"=", tex_template=my_template).scale(1.2).set_color(WHITE)
        question_mark = MathTex(r"?", tex_template=my_template).scale(1.2).set_color(WHITE)
        
        # Group them
        formula_group = VGroup(
            term1, term2, term3, term4, term5, term6, term_dots, eq_sym, question_mark
        )
        formula_group.arrange(RIGHT, buff=0.15)
        formula_group.move_to(UP * 2) # Move up to make space for graph
        
        self.play(Write(formula_group), run_time=3)
        self.wait(1)
        
        # ---------------------------------------------------------
        # 1.1 Clone Formula for Animation
        # ---------------------------------------------------------
        # User requested to keep the original formula visible ("always see the problem")
        # and use a copy for the animation.
        moving_group = formula_group.copy()
        self.add(moving_group)
        
        # ---------------------------------------------------------
        # 2. Build Axes
        # ---------------------------------------------------------
        # Max sum is pi^2/6 approx 1.645
        # X range: 1 to 20
        # Y range: 0 to 2
        
        # User requested to remove "= ?" when axes appear
        # Also remove Sn label
        
        axes = Axes(
            x_range=[0, 21, 1],
            y_range=[0, 2.0, 0.5],
            x_length=10,
            y_length=5,
            axis_config={"include_tip": True, "numbers_to_exclude": [0]},
        ).to_edge(DOWN, buff=0.5)
        
        # Add labels manually or use axis config
        # axes.add_coordinates() # Too cluttered maybe
        
        x_label = axes.get_x_axis_label("n")
        # y_label = axes.get_y_axis_label("S_n") # User requested to remove Sn
        
        # Previous instruction was to FadeOut eq and ?, but now we want to keep the problem visible.
        # So we just create axes.
        
        self.play(
            Create(axes), 
            Write(x_label), 
            run_time=1.5
        )
        self.wait(0.5)
        
        # ---------------------------------------------------------
        # 3. Calculate Partial Sums
        # ---------------------------------------------------------
        max_n = 20
        partial_sums = []
        current_sum = 0.0
        for n in range(1, max_n + 1):
            current_sum += 1 / (n**2)
            partial_sums.append(current_sum)
            
        # ---------------------------------------------------------
        # 4. Animate Points
        # ---------------------------------------------------------
        # Terms on screen: 1, 2, 3, 4, 5, 6, dots
        # We will transform terms into dots on the graph
        
        # User requested: after 1/6^2 flies, the "+ ..." should also fly to the next coordinate
        # terms_to_animate list should include term_dots
        
        # We use the moving_group terms for animation
        # formula_group structure: term1, term2, term3, term4, term5, term6, term_dots, eq_sym, question_mark
        # indices: 0, 1, 2, 3, 4, 5, 6
        
        terms_to_animate = [
            moving_group[0], # term1
            moving_group[1], # term2
            moving_group[2], # term3
            moving_group[3], # term4
            moving_group[4], # term5
            moving_group[5], # term6
            moving_group[6]  # term_dots
        ]
        dots = []
        
        for i, term in enumerate(terms_to_animate):
            n = i + 1
            val = partial_sums[i]
            target_pos = axes.c2p(n, val)
            
            new_dot = Dot(target_pos, color=WHITE, radius=0.08)
            
            # Transform term to dot
            # Note: We want the sum to accumulate.
            # Visualizing "term adds to sum" is tricky with just transforming.
            # But let's follow the style of wallis_graph_scene: transform term to the new point on graph.
            # The new point represents the Partial Sum S_n.
            
            self.play(
                Transform(term, new_dot),
                run_time=0.5
            )
            self.add(new_dot) # Add the dot object explicitly
            dots.append(new_dot)
            
            # Connect line
            if i > 0:
                prev_dot = dots[i-1]
                line = Line(prev_dot.get_center(), new_dot.get_center(), color=GREEN, stroke_width=4)
                self.play(Create(line), run_time=0.2)
            else:
                # First dot, maybe connect from 0? or just appear
                pass
                
        # ---------------------------------------------------------
        # 5. Add remaining points
        # ---------------------------------------------------------
        # We already animated up to n=7 (term_dots)
        # So remaining loop starts from n=8 (index 7)
        for i in range(7, max_n):
            n = i + 1
            val = partial_sums[i]
            target_pos = axes.c2p(n, val)
            
            new_dot = Dot(target_pos, color=WHITE, radius=0.08)
            prev_dot = dots[-1]
            
            line = Line(prev_dot.get_center(), new_dot.get_center(), color=GREEN, stroke_width=4)
            
            self.play(
                FadeIn(new_dot, scale=0.5),
                Create(line),
                run_time=0.1 # Faster
            )
            dots.append(new_dot)
            
        self.wait(1)
        
        # ---------------------------------------------------------
        # 6. Show Asymptote Line and Result
        # ---------------------------------------------------------
        target_val = PI**2 / 6
        line_start = axes.c2p(0, target_val)
        line_end = axes.c2p(21, target_val)
        
        yellow_line = Line(line_start, line_end, color=YELLOW)
        
        # User requested: show a "?" on the y-axis, then end.
        label_on_axis = MathTex(r"?", tex_template=my_template).scale(1.4).set_color(YELLOW)
        label_on_axis.move_to(axes.c2p(0, target_val) + LEFT * 0.5)
        
        self.play(Create(yellow_line), run_time=1.5)
        self.play(Write(label_on_axis))
        self.wait(2)
        
        # No reveal of pi^2/6 as requested
