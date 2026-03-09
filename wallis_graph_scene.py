from manim import *

class WallisGraphScene(Scene):
    def construct(self):
        self.camera.background_color = "#16161d"
        
        # ---------------------------------------------------------
        # 0. 辅助函数与常量定义 (复刻 wallis_product_scene.py)
        # ---------------------------------------------------------
        odd_hex = "FF8000"
        even_hex = "58C4DD"
        symbol_hex = "FFFFFF"
        
        my_template = TexTemplate()
        my_template.add_to_preamble(r"\usepackage{xcolor}")
        my_template.add_to_preamble(fr"\definecolor{{oddcolor}}{{HTML}}{{{odd_hex}}}")
        my_template.add_to_preamble(fr"\definecolor{{evencolor}}{{HTML}}{{{even_hex}}}")
        my_template.add_to_preamble(fr"\definecolor{{symbolcolor}}{{HTML}}{{{symbol_hex}}}")
        
        def colored_tex(content, color_name="evencolor"):
            return fr"\textcolor{{{color_name}}}{{{content}}}"

        # ---------------------------------------------------------
        # 1. 复刻公式 (10个部分)
        # ---------------------------------------------------------
        # Group 1: pi/2
        pi_half = MathTex(r"\frac{\pi}{2}", tex_template=my_template).scale(1.5).set_color(YELLOW)
        
        # Group 2: =
        eq = MathTex(r"=", tex_template=my_template).scale(1.5).set_color(YELLOW)
        
        # Helper to create fraction terms
        def create_term(numer, denom, show_times=True):
            n_str = colored_tex(str(numer), "evencolor")
            d_str = colored_tex(str(denom), "oddcolor")
            frac = fr"\frac{{{n_str}}}{{{d_str}}}"
            if show_times:
                times = colored_tex(r"\times", "symbolcolor")
                tex_str = fr"{times} {frac}"
            else:
                tex_str = frac
            return MathTex(tex_str, tex_template=my_template).scale(1.5)

        # Group 3: 2/1 (No times symbol at start of RHS?) 
        # Checking original: expanded_formula starts after pi/2 =. 
        # Original code: expanded_formula = MathTex(get_expanded_wallis_tex()...)
        # get_expanded_wallis_tex starts with = then 2/1 without times?
        # Let's check get_expanded_wallis_tex in previous file:
        # eq = ... parts = [eq] ... n=1 ... append(2/1) ... append(times) ... append(2/3)
        # So it was: = 2/1 x 2/3 x 4/3 ...
        # So Group 3 (2/1) has NO times symbol.
        
        group3 = create_term(2, 1, show_times=False)
        group4 = create_term(2, 3, show_times=True)
        group5 = create_term(4, 3, show_times=True)
        group6 = create_term(4, 5, show_times=True)
        group7 = create_term(6, 5, show_times=True)
        group8 = create_term(6, 7, show_times=True)
        group9 = create_term(8, 7, show_times=True)
        
        # Group 10: x ...
        times_sym = colored_tex(r"\times", "symbolcolor")
        dots_sym = colored_tex(r"\cdots", "symbolcolor")
        group10 = MathTex(fr"{times_sym} {dots_sym}", tex_template=my_template).scale(1.5)

        # Organize into a VGroup for layout
        formula_group = VGroup(
            pi_half, eq, group3, group4, group5, group6, group7, group8, group9, group10
        )
        
        # Layout: Arrange them horizontally
        formula_group.arrange(RIGHT, buff=0.2)
        
        # Position centered initially (or slightly adjusted to look good)
        formula_group.move_to(ORIGIN)
        
        self.add(formula_group)
        self.wait(1)

        # ---------------------------------------------------------
        # 2. 坐标系构建
        # ---------------------------------------------------------
        # 在屏幕左下角定一个点，然后延伸出两条垂直的箭头
        # We'll use Axes for easier plotting, positioned at DL
        
        # Calculate max value roughly. Wallis product converges to pi/2 = 1.57.
        # Max value in early terms: 2, 4/3=1.33, 1.77, ...
        # Let's check max term. 2 is likely the max.
        # So Y axis up to 2.5 or 3 is enough.
        
        axes = Axes(
            x_range=[0, 17, 1],  # 16 steps
            y_range=[0, 2.5, 0.5],
            x_length=10,
            y_length=6,
            axis_config={"include_tip": True},
        ).to_edge(DL, buff=0.5)
        
        # Add axes labels if needed? User didn't strictly ask, but good for context.
        # User said "Two vertical arrows". Let's stick to simple axes.
        
        self.play(Create(axes), run_time=1.5)
        self.wait(0.5)

        # ---------------------------------------------------------
        # 3. pi/2 移动与等号消失
        # ---------------------------------------------------------
        # pi/2 move to y-axis at value pi/2
        target_y_val = PI / 2
        target_pi_pos = axes.c2p(0, target_y_val)
        # Move slightly left of the axis? Or on the tick? 
        # User says "left side vertical coordinate corresponding position".
        # Usually tick label position.
        
        # We need a copy or move the original.
        # "start moving, = disappears"
        
        self.play(
            FadeOut(eq),
            pi_half.animate.move_to(target_pi_pos + LEFT * 0.5).scale(0.7), # Scale down a bit for axis label
            run_time=1.0
        )
        
        # ---------------------------------------------------------
        # 4. 黄线绘制
        # ---------------------------------------------------------
        # y=pi/2 line
        # Start from axes y-axis to off screen right
        line_start = axes.c2p(0, target_y_val)
        # Extend line beyond the axes to ensure it goes off-screen
        # Axes ends at roughly x=3.5 (starts -7 + 10 width), screen right is 7.1
        # We need to go further right.
        line_end = line_start + RIGHT * 14 
        yellow_line = Line(line_start, line_end, color=YELLOW)
        
        self.play(Create(yellow_line), run_time=1.0)
        self.wait(0.5)

        # ---------------------------------------------------------
        # 5. 计算 Wallis 乘积数据
        # ---------------------------------------------------------
        # 16 terms
        # Term fractions:
        # n=1: 2/1
        # n=2: 2/3
        # n=3: 4/3
        # n=4: 4/5
        # n=5: 6/5
        # n=6: 6/7
        # n=7: 8/7
        # n=8: 8/9
        # ...
        
        wallis_values = []
        current_product = 1.0
        
        # Generate numerators and denominators
        # Numers: 2, 2, 4, 4, 6, 6, 8, 8... -> 2 * ceil(n/2)
        # Denoms: 1, 3, 3, 5, 5, 7, 7, 9... -> if n odd: 2*((n+1)/2)-1 = n? No.
        # n=1 (odd): 1. 2*1 - 1 = 1.
        # n=2 (even): 3. 2*2 - 1 = 3.
        # n=3 (odd): 3. 2*2 - 1 = 3. 
        # n=4 (even): 5.
        # Pattern for denom: 
        # n=1: 1
        # n=2: 3
        # n=3: 3
        # n=4: 5
        # n=5: 5
        # ...
        # d_n = 2 * floor((n+1)/2) + 1 ?
        # n=1: floor(1)=1 -> 3. No.
        # d_n:
        # if n is odd: 2*ceil(n/2) - 1. (n=1->1, n=3->3, n=5->5).
        # if n is even: 2*(n/2) + 1 = n+1. (n=2->3, n=4->5).
        # Wait.
        # Terms: 2/1, 2/3, 4/3, 4/5, 6/5, 6/7, 8/7, 8/9...
        # n=1: 2/1. Num=2, Den=1.
        # n=2: 2/3. Num=2, Den=3.
        # n=3: 4/3. Num=4, Den=3.
        # n=4: 4/5. Num=4, Den=5.
        # n=5: 6/5. Num=6, Den=5.
        # n=6: 6/7. Num=6, Den=7.
        
        # Correct logic:
        # Numerator: 2 * ((n+1)//2)
        # Denominator: 2 * (n//2) + 1
        
        for n in range(1, 17):
            numer = 2 * ((n + 1) // 2)
            denom = 2 * (n // 2) + 1
            term_val = numer / denom
            current_product *= term_val
            wallis_values.append(current_product)

        # ---------------------------------------------------------
        # 6. 动画：Groups 3-10 飞入
        # ---------------------------------------------------------
        # Groups mapping:
        # group3 (2/1) -> n=1
        # group4 (x2/3) -> n=2
        # ...
        # group9 (x8/7) -> n=7
        # group10 (x...) -> n=8
        
        formula_parts = [group3, group4, group5, group6, group7, group8, group9, group10]
        
        dots = [] # Store dots to draw lines
        
        for i, part in enumerate(formula_parts):
            n = i + 1 # 1 to 8
            val = wallis_values[i]
            target_pos = axes.c2p(n, val)
            
            # Create a Dot at target
            new_dot = Dot(target_pos, color=WHITE, radius=0.08)
            
            # Animation: Transform part to dot
            self.play(
                Transform(part, new_dot),
                run_time=0.5,
                rate_func=smooth
            )
            # Fix the dot in place (since Transform modifies the mobject, part becomes the dot)
            # But let's add a proper dot mobject to scene to be sure and for line drawing
            self.add(new_dot)
            dots.append(new_dot)
            
            # Draw line from previous dot if exists
            if i > 0:
                prev_dot = dots[i-1]
                line = Line(prev_dot.get_center(), new_dot.get_center(), color=GREEN, stroke_width=4)
                self.play(Create(line), run_time=0.2)
            else:
                # First point, maybe line from (0,0) or just point?
                # User says: "second point in place, connect to first; third ... connect to prev"
                # So for first point, just place it.
                pass
                
        # ---------------------------------------------------------
        # 7. 自动生成后续点 (n=9 to 16)
        # ---------------------------------------------------------
        for i in range(8, 16):
            n = i + 1
            val = wallis_values[i]
            target_pos = axes.c2p(n, val)
            
            new_dot = Dot(target_pos, color=WHITE, radius=0.08)
            prev_dot = dots[-1]
            

            line = Line(prev_dot.get_center(), new_dot.get_center(), color=GREEN, stroke_width=4)
            
            self.play(
                FadeIn(new_dot, scale=0.5),
                Create(line),
                run_time=0.3
            )
            dots.append(new_dot)
            
        self.wait(2)
