from manim import *

class FractionAnimatoin(Scene):
    def construct(self):
        # 我们定义三个配置，分别对应三行公式
        # prefix: 分子前面的白色部分
        # n_val: 分子最后的蓝色部分，也是分母重复的数字
        # denom_count: 分母中 n 的个数 (例如 1+1 是2个, 2+2+2 是3个)
        # pos: 这一行在屏幕上的位置
        configs = [
            {"prefix": "0 + ", "n_val": "1", "denom_count": 2, "pos": UP * 2.5},
            {"prefix": "0 + 1 + ", "n_val": "2", "denom_count": 3, "pos": ORIGIN},
            {"prefix": "0 + 1 + 2 + ", "n_val": "3", "denom_count": 4, "pos": DOWN * 2.5},
        ]

        for config in configs:
            self.animate_fraction_row(
                config["prefix"], 
                config["n_val"], 
                config["denom_count"], 
                config["pos"]
            )

    def animate_fraction_row(self, prefix_str, n_val_str, denom_count, position):
        # ----------------------
        # 1. 创建对象
        # ----------------------
        
        # 分子：拆分为 "前缀" (白色) 和 "最大项" (蓝色)
        # 作为一个整体 MathTex 创建，这样 Write 动画会连贯不停顿
        numerator = MathTex(prefix_str, n_val_str)
        numerator[0].set_color(WHITE)
        numerator[1].set_color(BLUE)
        
        # 分母：构造列表 ["1", "+", "1"] 这种形式，以便分开控制数字和加号
        # 列表推导式逻辑：如果是偶数位放数字，奇数位放 "+"
        denom_tex_list = []
        for i in range(denom_count * 2 - 1):
            if i % 2 == 0:
                denom_tex_list.append(n_val_str)
            else:
                denom_tex_list.append("+")
        
        denominator = MathTex(*denom_tex_list)
        
        # 分组分母元素：提取出所有的 n 和 所有的 +
        # range(0, len, 2) 取出索引 0, 2, 4... 即数字
        denom_ns = VGroup(*[denominator[i] for i in range(0, len(denominator), 2)])
        denom_others = VGroup(*[denominator[i] for i in range(1, len(denominator), 2)])
        
        # 颜色设置
        denom_ns.set_color(BLUE)
        denom_others.set_color(WHITE)

        # 分数线
        fraction_line = Line(LEFT, RIGHT)
        
        # 等号和问号/答案
        equals_sign = MathTex("=")
        question_mark = MathTex("?")
        answer = MathTex(r"\frac{1}{2}", color=YELLOW)

        # ----------------------
        # 2. 布局排版
        # ----------------------
        
        # 临时组合用于计算整体宽度和位置
        group = VGroup(numerator, fraction_line, denominator, equals_sign, question_mark)
        
        # 先排列相对位置
        fraction_line.match_width(numerator).scale(1.2) # 分数线比分子稍宽
        fraction_line.next_to(numerator, DOWN, buff=0.15)
        denominator.next_to(fraction_line, DOWN, buff=0.15)
        equals_sign.next_to(fraction_line, RIGHT, buff=0.3)
        question_mark.next_to(equals_sign, RIGHT, buff=0.2)
        answer.next_to(equals_sign, RIGHT, buff=0.2) # 答案位置同问号
        
        # 将整个组移动到指定坐标 (UP/ORIGIN/DOWN)
        VGroup(numerator, fraction_line, denominator, equals_sign, question_mark, answer).move_to(position)

        # ----------------------
        # 3. 动画执行序列
        # ----------------------
        
        # (1) 渲染分子 (不停顿：一次性Write整个对象)
        self.play(Write(numerator), run_time=1.0)
        
        # (2) 渲染分数线
        self.play(Create(fraction_line), run_time=0.5)
        
        # (3) 最大项分身到分母
        # 从 numerator[1] (那个蓝色的n) 变换出 denom_ns (分母里所有的n)
        self.play(
            TransformFromCopy(numerator[1], denom_ns),
            run_time=1.5,
            lag_ratio=0.1 # 稍微错开一点时间，增加视觉层次感
        )
        
        # (4) 补全分母的加号
        self.play(Write(denom_others), run_time=0.5)
        
        # (5) 渲染等号和问号
        self.play(
            Write(equals_sign),
            Write(question_mark),
            run_time=0.5
        )
        
        # (6) 等待2秒
        self.wait(2)
        
        # (7) 问号变为黄色 1/2
        self.play(Transform(question_mark, answer), run_time=0.5)
        
        # 稍微停顿一下再开始下一行
        self.wait(0.5)