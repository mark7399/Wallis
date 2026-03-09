from manim import *

class FractionMultiplicationScene(Scene):
    def construct(self):
        # 定义颜色常量
        ODD_COLOR = ORANGE
        EVEN_COLOR = BLUE
        
        # 1. 创建初始算式: 4/3 * 4/5
        # 分开创建部分以便处理，但 MathTex(a, b, c) 会自动组合
        equation = MathTex(r"\frac{4}{3}", r"\times", r"\frac{4}{5}").scale(3)
        
        # 染色辅助函数: 根据位置给分数的分子分母染色
        def color_fraction(frac_mob):
            # 获取分数整体的中心Y坐标
            center_y = frac_mob.get_center()[1]
            # 遍历分数的每一个子部件 (数字笔画、横线)
            for sub in frac_mob:
                sub_y = sub.get_center()[1]
                # 设定一个阈值，判断是在横线上方还是下方
                # 简单的分数的横线通常在中心附近
                if sub_y > center_y + 0.1: # 上方 (分子)
                    # 这里我们需要判断分子是奇数还是偶数
                    # 但根据题目 4/3 * 4/5 -> 4是偶(蓝), 3是奇(橙), 5是奇(橙)
                    # 为了通用性，这里硬编码或者基于内容判断比较难，直接根据题目特定逻辑：
                    # 分子(上方)都是4 -> 偶数 -> 蓝色
                    # 分母(下方)是3和5 -> 奇数 -> 橙色
                    # 注意：这只是针对当前题目的特定染色，通用逻辑需要更复杂的识别
                    # 对于第一个分数 4/3: 上4(蓝) 下3(橙)
                    # 对于第二个分数 4/5: 上4(蓝) 下5(橙)
                    # 对于结果 16/15: 上16(蓝) 下15(橙)
                    # 恰好符合：分子蓝色，分母橙色？
                    # 题目要求：奇数橙色，偶数蓝色。
                    # 4(偶)蓝, 3(奇)橙, 5(奇)橙, 16(偶)蓝, 15(奇)橙
                    # 所以确实是：分子全是蓝色，分母全是橙色
                    sub.set_color(EVEN_COLOR)
                elif sub_y < center_y - 0.1: # 下方 (分母)
                    sub.set_color(ODD_COLOR)
                # 中间的横线保持默认(白色)

        # 对第一个分数 4/3 染色
        color_fraction(equation[0])
        # 对第二个分数 4/5 染色
        color_fraction(equation[2])
        
        # 2. 创建结果: 16/15
        result = MathTex(r"\frac{16}{15}").scale(3)
        # 染色结果
        color_fraction(result[0])
        
        # 居中
        equation.move_to(ORIGIN)
        result.move_to(ORIGIN)
        
        # 动画流程 - 整体3秒
        # 分配：写出(0.8s) -> 停顿(0.2s) -> 变换(1.0s) -> 停顿(1.0s) = 3.0s
        
        self.play(Write(equation), run_time=0.8)
        self.wait(0.2)
        self.play(ReplacementTransform(equation, result), run_time=1.0)
        self.wait(1.0)
