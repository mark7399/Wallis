from manim import *

class CircleWithRadius(Scene):
    def construct(self):
        # 背景颜色
        self.camera.background_color = "#16161d"
        
        # 参数设置
        radius_val = 1.5
        line_width = 2
        
        # 上半圈为白色
        upper_arc = Arc(
            radius=radius_val,
            start_angle=0,
            angle=PI,
            color=WHITE,
            stroke_width=line_width
        )
        
        # 下半圈为蓝色
        lower_arc = Arc(
            radius=radius_val,
            start_angle=PI,
            angle=PI,
            color=BLUE,
            stroke_width=line_width
        )
        
        # 从圆心向右有一条黄色的半径
        radius_line = Line(
            start=ORIGIN,
            end=RIGHT * radius_val,
            color=YELLOW,
            stroke_width=line_width
        )
        
        # 半径上有个r
        r_label = MathTex("r").next_to(radius_line, UP, buff=0.1)
        
        # 下半圈有一个分式C/2
        # 将其放置在下半圆弧的下方
        c_div_2 = MathTex(r"\frac{C}{2}")
        c_div_2.next_to(lower_arc, DOWN, buff=0.1)
        
        # 添加所有对象到场景中
        self.add(upper_arc, lower_arc, radius_line, r_label, c_div_2)
        self.wait(1)

        # 动画部分
        
        # 目标状态对象
        # C 标签，位于上半圆弧上方
        c_label = MathTex("C").next_to(upper_arc, UP, buff=0.2)
        
        # 左侧半径
        left_radius_line = Line(
            start=ORIGIN,
            end=LEFT * radius_val,
            color=YELLOW,
            stroke_width=line_width
        )
        
        # 2r 标签，位于圆心上方（或者整个直径上方）
        two_r_label = MathTex("2r").next_to(ORIGIN, UP, buff=0.2)
        
        # d 标签，位置同 2r
        d_label = MathTex("d").next_to(ORIGIN, UP, buff=0.2)
        
        # 执行同步动画
        self.play(
            # 上半圈变成蓝色
            upper_arc.animate.set_color(BLUE),
            # C/2 变成 C 并移动到上方
            Transform(c_div_2, c_label),
            # 从圆心向左伸出黄色的半径
            Create(left_radius_line),
            # r 向圆心移动变成 2r
            Transform(r_label, two_r_label),
            run_time=2
        )
        
        # 2r 最终变成 d
        self.play(
            Transform(r_label, d_label)
        )
        self.wait(1)

        # 新增动画：展示 C/d = pi
        
        # 构造分式 C/d = pi
        numerator = MathTex("C")
        denominator = MathTex("d")
        fraction_bar = Line(LEFT, RIGHT).match_width(VGroup(numerator, denominator)).scale(1.2)
        # 将分子分母和分数线组合成一个分式
        fraction = VGroup(numerator, fraction_bar, denominator).arrange(DOWN, buff=0.1)
        
        equals = MathTex("=")
        pi_sym = MathTex(r"\pi", color=YELLOW)
        
        # 组合整个方程并定位
        # 统一设置方程高度，确保Radius 2的圆（高2.0）上方有空间
        equation_y = 3.0
        equation_group = VGroup(fraction, equals, pi_sym).arrange(RIGHT, buff=0.2)
        equation_group.move_to(UP * equation_y)
        
        # 1. C 和 d 飞到指定分式位置，同时显示分数线
        # 直接变换 c_div_2 (此时显示为C) 和 r_label (此时显示为d)
        # 这样它们就会从圆上“消失”（移动到分式位置）
        self.play(
            Transform(c_div_2, numerator),
            Transform(r_label, denominator),
            Create(fraction_bar)
        )
        
        # 2. 显示白色 =
        self.play(Write(equals))
        
        # 3. 显示黄色 pi
        self.play(Write(pi_sym))
        
        self.wait(1)

        # 新增部分：左右两侧的圆
        
        # 左侧圆，半径为1
        # 左侧位置调整为 -4.5
        left_circle_pos = LEFT * 4.5
        left_circle_group = self.create_final_circle_group(1)
        left_circle_group.move_to(left_circle_pos)
        
        left_equation = equation_group.copy()
        # 保持y高度一致，x对齐圆心
        left_equation.move_to([left_circle_pos[0], equation_y, 0])

        # 右侧圆，半径为2
        # 右侧位置调整为 4.5
        right_circle_pos = RIGHT * 4.5
        right_circle_group = self.create_final_circle_group(2)
        right_circle_group.move_to(right_circle_pos)

        right_equation = equation_group.copy()
        right_equation.move_to([right_circle_pos[0], equation_y, 0])

        # 先显示左右两个圆
        self.play(
            Create(left_circle_group),
            Create(right_circle_group)
        )
        
        # 等待2秒
        self.wait(2)

        self.play(
            Write(left_equation),
            Write(right_equation)
        )
        self.wait(2)
        
        # 1. 取消左右两圆和左右公式的显示
        self.play(
            FadeOut(left_circle_group),
            FadeOut(right_circle_group),
            FadeOut(left_equation),
            FadeOut(right_equation)
        )
        self.wait(1)

        # 2. 把中间 C/d=pi 中的 d 变成 2r
        # 这里的 denominator 是 r_label (变换而来)，当前显示为 d
        # 我们要将其变回 2r
        two_r_new = MathTex("2r").move_to(r_label.get_center())
        
        self.play(
            Transform(r_label, two_r_new)
        )
        self.wait(1)

        # 3. r 飞到 pi 右侧
        # 分解 2r 为 2 和 r
        # 注意：r_label 现在显示的是 2r (作为 MathTex)
        # 我们需要创建一个独立的 2 和 r 来分别控制
        # 此时 r_label 的内容是 "2r"
        
        # 创建新的 C/2 和 pi*r 结构来引导动画目标位置
        # 目标结构： C/2 = pi * r
        
        # 现在的结构是 equation_group: [fraction(C / 2r), equals, pi]
        # fraction: [numerator(C), fraction_bar, denominator(2r)]
        
        # 创建一个临时的 2 和 r 对象，位置在当前分母的位置
        self.two_part = MathTex("2")
        self.r_part = MathTex("r").set_color(WHITE)
        # 将它们组合并移动到当前分母位置
        denom_group = VGroup(self.two_part, self.r_part).arrange(RIGHT, buff=0.05).move_to(r_label.get_center())
        
        # 替换显示的 2r 为分开的 2 和 r
        self.remove(r_label)
        self.add(denom_group)
        
        # 定义 r 的目标位置：在 pi 的右侧
        # 获取 pi 的位置
        pi_pos = pi_sym.get_center()
        # r 的目标位置在 pi 右侧，减少间距
        r_target_pos = pi_pos + RIGHT * 0.30
        
        # 定义 2 的目标位置：与 C 同一条垂线（即分式的中心 x 坐标）
        # 获取分式 C (numerator) 的 x 坐标
        c_x = c_div_2.get_center()[0]
        # 保持 2 的 y 坐标不变，只改变 x 坐标
        two_target_pos = [c_x, self.two_part.get_center()[1], 0]
        
        # 执行移动动画，同时改变圆的样式
        self.play(
            self.r_part.animate.move_to(r_target_pos),
            self.two_part.animate.move_to(two_target_pos),
            # 上半圈变成白色
            upper_arc.animate.set_color(WHITE),
            # Fadeout向左的黄色半径
            FadeOut(left_radius_line)
        )
        
        self.wait(2)

        # 4. 顶部式子变换
        # 当前状态: C/2 = pi * r
        # 需要变为: r * C/2 = pi * r * r
        
        # 创建新的 r 和乘号
        # 左侧的 r 和乘号
        r_left = MathTex("r").set_color(WHITE)
        dot_left = MathTex(r"\cdot")
        
        # 右侧的乘号和 r
        dot_right = MathTex(r"\cdot")
        r_right = MathTex("r").set_color(WHITE)
        
        # 现在的组合部件
        # equation_group 中包含: fraction(numerator, fraction_bar, denominator), equals, pi_sym
        # 另外还有独立控制的 r_part (在pi右侧) 和 two_part (分母)
        # 注意: numerator(C), fraction_bar, two_part(2) 组成了 C/2
        
        # 重新组织左侧 C/2 为一个组，方便移动
        left_fraction_group = VGroup(c_div_2, fraction_bar, self.two_part)
        
        # 重新组织右侧 pi * r
        right_term_group = VGroup(pi_sym, self.r_part)
        
        # 目标布局: r_left * (C/2) = (pi * r) * r_right
        
        equation_center = VGroup(
            c_div_2,
            fraction_bar,
            self.two_part,
            equals,
            pi_sym,
            self.r_part,
        ).get_center()
        layout_group = VGroup(
            r_left,
            dot_left,
            left_fraction_group.copy(),
            equals.copy(),
            right_term_group.copy(),
            dot_right,
            r_right,
        ).arrange(RIGHT, buff=0.1)
        layout_group.move_to(equation_center)
        
        # 播放添加 r 的动画
        self.play(
            # 左侧添加 r *
            Write(r_left),
            Write(dot_left),
            # 调整 C/2 的位置
            left_fraction_group.animate.move_to(layout_group[2].get_center()),
            # 调整 = 的位置
            equals.animate.move_to(layout_group[3].get_center()),
            # 调整 pi * r 的位置
            right_term_group.animate.move_to(layout_group[4].get_center()),
            # 右侧添加 * r
            Write(dot_right),
            Write(r_right)
        )
        self.wait(1)
        
        # 5. 转化为 S = pi * r^2
        # 左边 r * C/2 -> S
        # 右边 r * r -> r^2
        
        # 左侧目标: S
        s_sym = MathTex("S").move_to(VGroup(r_left, dot_left, left_fraction_group).get_center())
        
        # 右侧目标: pi r^2
        # 我们需要保留 pi，只变换 r * r 为 r^2
        # r_squared 应该包含 r 和 上标 2
        r_squared_target = MathTex(r"r^2").set_color(WHITE)
        pi_dummy = pi_sym.copy()
        right_final_group = VGroup(pi_dummy, r_squared_target).arrange(RIGHT, buff=0.1)
        # 保持 = 号位置不变，重新定位右侧部分
        right_final_group.next_to(equals, RIGHT, buff=0.2)
        r_squared_target.match_y(pi_dummy)
        r_squared_target.shift(UP * (r_squared_target.height * 0.25))
        pi_target_pos = pi_dummy.get_center()
        
        self.play(
            # 左侧变换为 S
            Transform(VGroup(r_left, dot_left, left_fraction_group), s_sym),
            # 右侧 r * r 变换为 r^2
            Transform(VGroup(self.r_part, dot_right, r_right), r_squared_target),
            # pi 移动到新位置
            pi_sym.animate.move_to(pi_target_pos)
        )

    def create_final_circle_group(self, radius):
        """创建一个最终状态的圆组合（无C和d标签）"""
        line_width = 2
        
        upper_arc = Arc(
            radius=radius,
            start_angle=0,
            angle=PI,
            color=BLUE,
            stroke_width=line_width
        )
        
        lower_arc = Arc(
            radius=radius,
            start_angle=PI,
            angle=PI,
            color=BLUE,
            stroke_width=line_width
        )
        
        right_radius_line = Line(
            start=ORIGIN,
            end=RIGHT * radius,
            color=YELLOW,
            stroke_width=line_width
        )
        
        left_radius_line = Line(
            start=ORIGIN,
            end=LEFT * radius,
            color=YELLOW,
            stroke_width=line_width
        )

        # 不包含 C 和 d 标签
        return VGroup(upper_arc, lower_arc, right_radius_line, left_radius_line)
