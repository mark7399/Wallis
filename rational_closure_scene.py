from manim import *
import random

class RationalClosureScene(Scene):
    def construct(self):
        # 1. 场景设置
        # 创建蓝色椭圆，代表有理数集合
        rational_set = Ellipse(width=12, height=7, color=BLUE)
        # 调整 label 位置：原本是 next_to(..., UP)，现在改为 move_to 并向下调整放入椭圆内
        # 例如放在椭圆顶部内部
        rational_set_label = Tex("Rational Numbers $\mathbb{Q}$", color=BLUE).move_to(rational_set.get_top() + DOWN * 1.0)
        
        self.play(Create(rational_set), Write(rational_set_label), run_time=1.5)
        
        # 2. 准备数据
        # 我们需要生成一些算式组。
        # 规则：
        # - 两个两个一组 (Pair)
        # - 三个三个一组 (Triplet, 最多两组)
        # - 散乱分布，但在同一高度
        # - 大部分数字是分数
        # - 结果也要有几个是分式
        
        # 定义一些颜色供随机选择
        colors = [RED, GREEN, YELLOW, PURPLE, PINK, TEAL, ORANGE, GOLD, MAROON]
        
        def get_random_color():
            return random.choice(colors)

        # 定义算式数据结构
        # (操作数列表, 运算符列表, 结果, 位置)
        # 位置是相对于椭圆中心的偏移
        
        groups_data = [
            # Triplets (2组)
            {
                "nums": [r"\frac{1}{2}", r"\frac{1}{3}", r"\frac{1}{6}"],
                "ops": ["+", "+"],
                "res": "1",
                "pos": UP * 1.5 + LEFT * 3.5
            },
            {
                "nums": [r"\frac{3}{4}", "2", r"\frac{1}{4}"],
                "ops": [r"\times", "+"],
                "res": r"\frac{7}{4}", # 结果是分式
                "pos": UP * 1.5 + RIGHT * 3.5
            },
            # Pairs
            {
                "nums": [r"\frac{5}{2}", r"\frac{2}{5}"],
                "ops": [r"\times"],
                "res": "1",
                "pos": LEFT * 4.5
            },
            {
                "nums": [r"\frac{7}{8}", r"\frac{3}{8}"],
                "ops": ["-"],
                "res": r"\frac{1}{2}", # 结果是分式
                "pos": RIGHT * 4.5
            },
            {
                "nums": [r"-\frac{1}{3}", r"\frac{4}{3}"],
                "ops": ["+"],
                "res": "1",
                "pos": DOWN * 1.5 + LEFT * 2.5
            },
            {
                "nums": [r"\frac{2}{7}", r"\frac{5}{7}"],
                "ops": ["+"],
                "res": "1",
                "pos": DOWN * 1.5 + RIGHT * 2.5
            },
            {
                "nums": [r"\frac{8}{3}", "2"],
                "ops": [r"\div"],
                "res": r"\frac{4}{3}", # 结果是分式
                "pos": UP * 0 + LEFT * 0 # 中心
            },
            # 增加一些更散乱的
            {
                 "nums": ["5", r"\frac{1}{5}"],
                 "ops": ["+"],
                 "res": r"\frac{26}{5}", # 结果是分式
                 "pos": DOWN * 0.5 + LEFT * 4
            },
             {
                 "nums": [r"\frac{9}{2}", r"\frac{3}{2}"],
                 "ops": [r"\div"],
                 "res": "3",
                 "pos": DOWN * 0.5 + RIGHT * 4
            }
        ]

        # 容器用于存储动画对象
        all_number_groups = VGroup()
        all_ops_groups = VGroup()
        all_results = VGroup()
        
        animations_show_nums = []
        animations_show_ops = []
        animations_transform = []

        for data in groups_data:
            nums_tex = data["nums"]
            ops_tex = data["ops"]
            res_tex = data["res"]
            pos = data["pos"]
            
            # 创建数字对象
            # 为了保证间距，我们先创建一个包含占位符的整体 MathTex，然后只显示数字
            # 或者，分别创建数字，手动排列
            
            current_group_nums = VGroup()
            current_group_ops = VGroup()
            
            # 构建一个临时字符串来测量宽度，以便居中
            # 例如: "3 + 2 - 1"
            full_str_list = []
            for i, num in enumerate(nums_tex):
                full_str_list.append(num)
                if i < len(ops_tex):
                    full_str_list.append(ops_tex[i])
            
            # 创建完整的表达式用于对齐
            # 注意：这里我们分别创建单独的 MathTex 以便独立控制颜色和动画
            
            # 策略：先在原点创建，排列好，然后整体移动到 pos
            
            # 创建第一个数字
            m_num = MathTex(nums_tex[0], color=get_random_color()).scale(1.2)
            current_group_nums.add(m_num)
            
            last_obj = m_num
            
            # 依次添加 运算符 和 后续数字
            for i, op in enumerate(ops_tex):
                # 运算符
                m_op = MathTex(op).scale(1.2)
                m_op.next_to(last_obj, RIGHT, buff=0.3) # 符号间距
                current_group_ops.add(m_op)
                
                # 下一个数字
                m_next_num = MathTex(nums_tex[i+1], color=get_random_color()).scale(1.2)
                m_next_num.next_to(m_op, RIGHT, buff=0.3)
                current_group_nums.add(m_next_num)
                
                last_obj = m_next_num
            
            # 将这个组 (数字+运算符) 组合起来定位置
            full_group = VGroup(current_group_nums, current_group_ops)
            full_group.move_to(pos)
            
            # 收集数字动画 (FadeIn)
            animations_show_nums.append(FadeIn(current_group_nums, shift=UP*0.2, scale=0.8))
            
            # 收集运算符动画 (Write)
            animations_show_ops.append(Write(current_group_ops))
            
            # 准备结果对象
            m_result = MathTex(res_tex, color=get_random_color()).scale(1.2)
            m_result.move_to(full_group.get_center()) # 结果出现在算式的中心
            
            # 收集变换动画
            # ReplacementTransform: 算式 -> 结果
            animations_transform.append(ReplacementTransform(full_group, m_result))
            all_results.add(m_result)

        # 3. 执行动画
        # 目标时间轴：
        # 0s - 1.5s: 椭圆和标签 (已定义 run_time=1.5)
        # 1.5s - 5.0s: 显示所有数字 (散乱分布) (时长 3.5s)
        # 5.0s - 6.0s: 显示运算符 (时长 1.0s)
        # 6.0s - 7.0s: 停顿 (时长 1.0s)
        # 7.0s - 8.0s: 转化为结果 (时长 1.0s)
        
        # 步骤 1: 显示所有数字 (1.5s -> 5.0s, duration=3.5s)
        self.play(*animations_show_nums, run_time=3.5)
        
        # 步骤 2: 显示运算符 (5.0s -> 6.0s, duration=1.0s)
        self.play(*animations_show_ops, run_time=1.0)
        
        # 步骤 3: 停顿，等待到第7秒 (6.0s -> 7.0s, duration=1.0s)
        self.wait(1.0)
        
        # 步骤 4: 转化为结果 (7.0s -> 8.0s, duration=1.0s)
        self.play(*animations_transform, run_time=1.0)
        
        # 结束后可以稍微停顿一下，或者就此结束
        self.wait(0.5)

