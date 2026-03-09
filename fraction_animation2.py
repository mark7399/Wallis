from manim import *

class FractionAnimatoin(Scene):
    def construct(self):
        # 我们定义三个配置，分别对应三行公式
        configs = [
            {"prefix": "0 + ", "n_val": "1", "denom_count": 2, "ans": r"\frac{1}{2}", "pos": UP * 2.5},
            {"prefix": "0 + 1 + ", "n_val": "4", "denom_count": 3, "ans": r"\frac{5}{12}", "pos": ORIGIN},
            {"prefix": "0 + 1 + 4 + ", "n_val": "9", "denom_count": 4, "ans": r"\frac{14}{36}", "pos": DOWN * 2.5},
        ]

        # Store answers for extension logic
        row_answers = []

        # 1. Run Row 1
        # Initial answer 1/2 is WHITE (approximation)
        ans1 = self.animate_fraction_row(configs[0]["prefix"], configs[0]["n_val"], configs[0]["denom_count"], configs[0]["ans"], configs[0]["pos"], ans_color=WHITE)
        row_answers.append(ans1)

        # 2. Run Row 2
        # Initial answer 5/12 is WHITE
        ans2 = self.animate_fraction_row(configs[1]["prefix"], configs[1]["n_val"], configs[1]["denom_count"], configs[1]["ans"], configs[1]["pos"], ans_color=WHITE)
        row_answers.append(ans2)

        # 3. Run Row 3
        # Initial answer 14/36 is WHITE
        ans3 = self.animate_fraction_row(configs[2]["prefix"], configs[2]["n_val"], configs[2]["denom_count"], configs[2]["ans"], configs[2]["pos"], ans_color=WHITE)
        row_answers.append(ans3)

        self.wait(1)

        # --- Extensions ---

        # 1. Process Row 2 Extension First
        # = 4/12 + 1/12 -> = 1/3 + 1/12
        
        # Step 1: Show = 4/12 + 1/12
        # 4/12 is YELLOW (will become 1/3), 1/12 is WHITE
        # Equals sign WHITE
        row2_ext_1 = MathTex("=", r"\frac{4}{12}", "+", r"\frac{1}{12}")
        row2_ext_1[0].set_color(WHITE) # =
        row2_ext_1[1].set_color(YELLOW) # 4/12
        row2_ext_1[2].set_color(WHITE) # +
        row2_ext_1[3].set_color(WHITE) # 1/12
        
        row2_ext_1.next_to(row_answers[1], RIGHT, buff=0.2)
        
        self.play(Write(row2_ext_1))
        self.wait(0.5)
        
        # Step 2: Simplify 4/12 -> 1/3
        # Target: = 1/3 + 1/12
        # 1/3 is YELLOW, 1/12 is WHITE
        row2_ext_2 = MathTex("=", r"\frac{1}{3}", "+", r"\frac{1}{12}")
        row2_ext_2[0].set_color(WHITE)
        row2_ext_2[1].set_color(YELLOW) # 1/3
        row2_ext_2[2].set_color(WHITE)
        row2_ext_2[3].set_color(WHITE)
        
        row2_ext_2.next_to(row_answers[1], RIGHT, buff=0.2)
        
        self.play(TransformMatchingTex(row2_ext_1, row2_ext_2))
        self.wait(1)

        # 2. Simultaneously Process Row 1 and Row 3 Extensions
        
        # Row 1 Extension: = 1/3 + 1/6
        # 1/3 YELLOW, 1/6 WHITE
        row1_ext = MathTex("=", r"\frac{1}{3}", "+", r"\frac{1}{6}")
        row1_ext[0].set_color(WHITE)
        row1_ext[1].set_color(YELLOW) # 1/3
        row1_ext[2].set_color(WHITE)
        row1_ext[3].set_color(WHITE)
        
        row1_ext.next_to(row_answers[0], RIGHT, buff=0.2)
        
        # Row 3 Extension: = 12/36 + 2/36
        # 12/36 YELLOW (will become 1/3), 2/36 WHITE
        row3_ext_1 = MathTex("=", r"\frac{12}{36}", "+", r"\frac{2}{36}")
        row3_ext_1[0].set_color(WHITE)
        row3_ext_1[1].set_color(YELLOW) # 12/36
        row3_ext_1[2].set_color(WHITE)
        row3_ext_1[3].set_color(WHITE)
        
        row3_ext_1.next_to(row_answers[2], RIGHT, buff=0.2)
        
        self.play(
            Write(row1_ext),
            Write(row3_ext_1),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Step 2 for Row 3: Simplify 12/36 -> 1/3, 2/36 -> 1/18
        # Target: = 1/3 + 1/18
        # 1/3 YELLOW, 1/18 WHITE
        row3_ext_2 = MathTex("=", r"\frac{1}{3}", "+", r"\frac{1}{18}")
        row3_ext_2[0].set_color(WHITE)
        row3_ext_2[1].set_color(YELLOW) # 1/3
        row3_ext_2[2].set_color(WHITE)
        row3_ext_2[3].set_color(WHITE)
        
        row3_ext_2.next_to(row_answers[2], RIGHT, buff=0.2)
        
        self.play(TransformMatchingTex(row3_ext_1, row3_ext_2))
        self.wait(2)


    def animate_fraction_row(self, prefix_str, n_val_str, denom_count, ans_str, position, extra_start_anims=None, ans_color=WHITE):
        # ----------------------
        # 1. 创建对象
        # ----------------------
        
        numerator = MathTex(prefix_str, n_val_str)
        numerator[0].set_color(WHITE)
        numerator[1].set_color(BLUE)
        
        denom_tex_list = []
        for i in range(denom_count * 2 - 1):
            if i % 2 == 0:
                denom_tex_list.append(n_val_str)
            else:
                denom_tex_list.append("+")
        
        denominator = MathTex(*denom_tex_list)
        
        denom_ns = VGroup(*[denominator[i] for i in range(0, len(denominator), 2)])
        denom_others = VGroup(*[denominator[i] for i in range(1, len(denominator), 2)])
        
        denom_ns.set_color(BLUE)
        denom_others.set_color(WHITE)

        fraction_line = Line(LEFT, RIGHT)
        
        equals_sign = MathTex("=")
        equals_sign.set_color(WHITE)
        
        question_mark = MathTex("?")
        answer = MathTex(ans_str, color=ans_color)

        # ----------------------
        # 2. 布局排版
        # ----------------------
        
        group = VGroup(numerator, fraction_line, denominator, equals_sign, question_mark)
        
        fraction_line.match_width(numerator).scale(1.2)
        fraction_line.next_to(numerator, DOWN, buff=0.15)
        denominator.next_to(fraction_line, DOWN, buff=0.15)
        equals_sign.next_to(fraction_line, RIGHT, buff=0.3)
        question_mark.next_to(equals_sign, RIGHT, buff=0.2)
        answer.next_to(equals_sign, RIGHT, buff=0.2)
        
        full_group = VGroup(numerator, fraction_line, denominator, equals_sign, question_mark, answer)
        full_group.move_to(position)

        # ----------------------
        # 3. 动画执行序列
        # ----------------------
        
        # (1) 渲染分子 (支持并行播放 extra_start_anims)
        if extra_start_anims:
             self.play(Write(numerator), *extra_start_anims, run_time=1.0)
        else:
             self.play(Write(numerator), run_time=1.0)
        
        self.play(Create(fraction_line), run_time=0.5)
        
        self.play(
            TransformFromCopy(numerator[1], denom_ns),
            run_time=1.5,
            lag_ratio=0.1
        )
        
        self.play(Write(denom_others), run_time=0.5)
        
        self.play(
            Write(equals_sign),
            Write(question_mark),
            run_time=0.5
        )
        
        self.wait(1) # Reduced wait time slightly for flow
        
        self.play(Transform(question_mark, answer), run_time=0.5)
        
        self.wait(0.5)
        
        return answer # Return the answer object for positioning extensions
