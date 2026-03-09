from manim import *
import numpy as np

class PolygonFullConnect(ThreeDScene):
    def construct(self):
        # 1. 基础设置
        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)
        # 调整到俯视角度，方便观察2D变化
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=1)
        
        radius = 3
        circle = Circle(radius=radius, color=WHITE,stroke_width=2)
        center = circle.get_center()
        
        # 2. 确定定点 (Top point, 90 degrees)
        # 隐藏定点和文字
        fixed_angle = 90 * DEGREES
        # fixed_point = Dot(point=circle.point_at_angle(fixed_angle), color=RED, radius=0.1)
        # fixed_label = Text("定点", font_size=20).next_to(fixed_point, UP)
        
        self.add(circle) # , fixed_point, fixed_label)
        self.wait(0.5)

        # 3. 初始状态：内接三角形 (n=3)
        # 角度: 90, 210, 330
        angles = [90 * DEGREES, 210 * DEGREES, 330 * DEGREES]
        
        # 使用列表管理所有点对象
        dots = []
        for a in angles:
            d = Dot(circle.point_at_angle(a), radius=0) # 隐藏点
            dots.append(d)
        
        # 辅助函数：创建动态线
        def create_dynamic_line(d1, d2):
            return always_redraw(lambda: Line(d1.get_center(), d2.get_center(), color=WHITE, stroke_width=2, stroke_opacity=0.5))

        # 初始连线 (三角形)
        lines = VGroup()
        # 全连接逻辑
        lines.add(create_dynamic_line(dots[0], dots[1]))
        lines.add(create_dynamic_line(dots[1], dots[2]))
        lines.add(create_dynamic_line(dots[2], dots[0]))
        
        self.add(lines) # 直接添加，不需要 FadeIn 点
        self.wait(1)
        
        # 4. 循环 n 从 3 到 10
        target_n_limit = 96
        
        for next_n in range(4, target_n_limit + 1):
            # Step 1: 从右下顶点 (当前最后一个点) 生成新点
            last_dot = dots[-1]
            spawn_pos = last_dot.get_center()
            new_dot = Dot(spawn_pos, radius=0) # 隐藏新点
            
            # Step 2: 连接新点与圆上目前所有点
            new_lines = VGroup()
            for existing_dot in dots:
                # 创建连接线
                new_lines.add(create_dynamic_line(new_dot, existing_dot))
            
            # 将新点加入列表
            dots.append(new_dot)
            
            # 播放生成动画
            self.play(Create(new_lines), run_time=0.8)
            lines.add(new_lines)
            
            # Step 3: 移动除了定点外的所有点到 n 等分位置
            animations = []
            
            # 变色：不需要变色了，都是不可见的
            
            for k in range(next_n):
                # 跳过定点 (k=0)
                if k == 0:
                    continue
                    
                dot = dots[k]
                
                # 计算目标角度
                target_angle = 90 * DEGREES + k * (360 * DEGREES / next_n)
                
                # 计算起始角度
                if k < next_n - 1:
                    start_a = 90 * DEGREES + k * (360 * DEGREES / (next_n - 1))
                else:
                    # 新点起始位置是旧的最后一个点的位置
                    start_a = 90 * DEGREES + (next_n - 2) * (360 * DEGREES / (next_n - 1))
                
                angle_diff = target_angle - start_a
                
                # 使用 Arc 移动
                if abs(angle_diff) > 1e-6:
                    arc = Arc(
                        radius=radius,
                        start_angle=start_a,
                        angle=angle_diff,
                        arc_center=center
                    )
                    animations.append(MoveAlongPath(dot, arc))
            
            self.play(*animations, run_time=1.5)
            self.wait(0.5)

