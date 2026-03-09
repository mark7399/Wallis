from manim import *

class ExtendedFractionAnimation(Scene):
    def construct(self):
        # 1. 创建对象
        # -----------------------------------------
        
        # 分子：0 + 1 + 4 + 9 + ... + n^2
        # 我们将 "n^2" 作为蓝色部分
        numerator = MathTex(r"0 + 1 + 4 + 9 + \cdots + ", r"n^2")
        
        # 设置颜色
        numerator[0].set_color(WHITE)
        numerator[1].set_color(BLUE)
        
        # 分母：n^2 + n^2 + ... + n^2
        denominator = MathTex(r"n^2 + n^2 + n^2 + n^2 + \cdots + n^2")
        
        # 分离分母中的元素
        denom_parts = []
        # 4个 n^2 + ... + 1个 n^2
        for _ in range(4):
            denom_parts.append(MathTex("n^2", color=BLUE))
            denom_parts.append(MathTex("+", color=WHITE))
        denom_parts.append(MathTex(r"\cdots", color=WHITE))
        denom_parts.append(MathTex("+", color=WHITE))
        denom_parts.append(MathTex("n^2", color=BLUE))
        
        denominator_group = VGroup(*denom_parts).arrange(RIGHT, buff=0.1)
        
        # 提取 n^2 组和 其他符号组
        # Indices for n^2: 0, 2, 4, 6, 10
        # Indices for others: 1, 3, 5, 7, 8, 9
        denom_ns = VGroup(*[denom_parts[i] for i in [0, 2, 4, 6, 10]])
        denom_others = VGroup(*[denom_parts[i] for i in [1, 3, 5, 7, 8, 9]])
        
        # 分数线
        fraction_line = Line(LEFT, RIGHT)
        
        # 等号和答案
        equals_sign = MathTex("=")
        
        # 答案应该是 1/3 + 1/6n
        # 1/3 is Yellow
        # + is White
        # 1/6n: 1/6 is White, n is Blue
        # MathTex 拆分： "1/3", "+", "1", "/", "6", "n"
        # Use separate parts to control colors easily
        answer_part1 = MathTex(r"\frac{1}{3}", color=YELLOW)
        answer_plus = MathTex("+", color=WHITE)
        # For 1/6n, it's usually written as \frac{1}{6n}
        answer_part2 = MathTex(r"\frac{1}{6", r"n}") 
        # Index 0: 1/6 (White)
        # Index 1: n (Blue)
        answer_part2[0].set_color(WHITE)
        answer_part2[1].set_color(BLUE)
        
        answer = VGroup(answer_part1, answer_plus, answer_part2).arrange(RIGHT, buff=0.1)
        
        # 2. 布局排版
        # -----------------------------------------
        
        numerator.move_to(UP * 0.8)
        
        fraction_line.match_width(numerator).scale(1.1)
        fraction_line.next_to(numerator, DOWN, buff=0.2)
        
        denominator_group.next_to(fraction_line, DOWN, buff=0.2)
        
        equals_sign.next_to(fraction_line, RIGHT, buff=0.4)
        answer.next_to(equals_sign, RIGHT, buff=0.2)
        
        full_group = VGroup(numerator, fraction_line, denominator_group, equals_sign, answer)
        full_group.move_to(ORIGIN)
        
        # 3. 执行动画 sequence
        # -----------------------------------------
        
        # 第一步：渲染白色分子部分
        self.play(Write(numerator[0]), run_time=1.5)
        self.wait(0.5)
        
        # 第二步：渲染蓝色 n^2
        self.play(Write(numerator[1]), run_time=0.5)
        self.wait(0.5)
        
        # 第三步：蓝色 n^2 分身到分母位置
        animations = [
            TransformFromCopy(numerator[1], target_n) 
            for target_n in denom_ns
        ]
        
        self.play(*animations, run_time=2, lag_ratio=0.1)
        self.wait(0.5)
        
        # 第四步：添加分母的加号 (白色)
        self.play(Write(denom_others), run_time=1)
        self.wait(0.5)
        
        # 第五步：渲染分数线、等号、以及答案
        self.play(
            Create(fraction_line),
            Write(equals_sign),
            Write(answer),
            run_time=1.5
        )
        
        self.wait(3)
