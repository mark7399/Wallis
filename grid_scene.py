import math
from manim import *

class GridScene(MovingCameraScene):
    def construct(self):
        # 初始背景为黑色
        self.camera.background_color = BLACK
        
        # --- 介绍部分 ---
        # 显式定义原点用于计算（现在位于全局原点）
        origin_point = ORIGIN
        
        # 创建一个覆盖全屏的数字平面（2D网格）
        grid = NumberPlane(
            x_range=[-20, 20],
            y_range=[-15, 15],
            background_line_style={
                "stroke_color": GREY,
                "stroke_width": 1,
                "stroke_opacity": 0.5,
            },
        )
        
        # 初始相机设置：缩小以查看整个圆（半径5 -> 直径10）
        # 默认帧高度为8.0。我们需要至少10。让我们使用12作为留白。
        zoom_factor = 1.5
        self.camera.frame.scale(zoom_factor)
        self.camera.frame.move_to(origin_point)

        # 创建完整的圆
        circle = Circle(radius=5, color=WHITE, stroke_width=3)
        circle.move_to(origin_point)

        # 1. 最初只显示圆
        self.add(circle)
        self.wait(1)
        
        # 2. 显示网格并将背景过渡到 #16161d
        # 创建一个背景矩形用于过渡
        # 相机帧高度是 8 * 1.5 = 12，宽度约为 21.3
        bg_rect = Rectangle(width=40, height=30, fill_color="#16161d", fill_opacity=1, stroke_width=0)
        bg_rect.set_z_index(-1) # 位于网格和圆的后面
        bg_rect.move_to(origin_point)

        self.play(
            Create(grid),
            FadeIn(bg_rect),
            run_time=2
        )
        
        # 设置实际背景并移除临时矩形
        self.camera.background_color = "#16161d"
        self.remove(bg_rect)
        
        self.wait(0.5)

        # 3. 绘制外部边界框（边长为10的正方形）
        bounding_box = Square(side_length=10, color=WHITE, stroke_width=3)
        bounding_box.move_to(origin_point)
        self.play(Create(bounding_box))
        self.wait(1)

        # 边界框消失
        self.play(Uncreate(bounding_box))
        
        # 4. 相机移动并放大，同时圆变为圆弧
        # 目标相机位置：(4.5, 2.5)
        # 目标物体：第一象限圆弧
        arc = Arc(
            radius=5,
            start_angle=0,
            angle=PI / 2,
            color=WHITE,
            stroke_width=3,
            arc_center=origin_point
        )
        
        self.play(
            self.camera.frame.animate.move_to([4.5, 2.5, 0]).scale(1/zoom_factor),
            ReplacementTransform(circle, arc),
            run_time=2
        )
        
        # --- 动画部分 ---
        
        # 在(8, 5)处显示 n=2
        n_label = MathTex("n=2")
        n_label.move_to([8, 5, 0])
        n_label.scale(1.2)
        self.play(Write(n_label), run_time=1)
        
        # l1: 从(0,0)到(0,5)的半径，初始在PI/2（沿Y轴）
        # 我们使用ValueTracker来控制角度（从PI/2降到0）
        angle_tracker = ValueTracker(PI / 2)
        
        # 创建 l1 线
        l1 = Line(
            origin_point, 
            origin_point + UP * 5, 
            color=WHITE, 
            stroke_width=3
        )
        
        # 半径R标签：显示在半径左侧，随半径移动
        label_R = MathTex("R").scale(1)
        
        def update_label_R(m):
            theta = angle_tracker.get_value()
            # 计算半径中点
            midpoint = np.array([2.5 * np.cos(theta), 2.5 * np.sin(theta), 0])
            # 计算法向量（向左）
            # 方向向量是 (cos, sin)，向左旋转90度是 (-sin, cos)
            normal = np.array([-np.sin(theta), np.cos(theta), 0])
            # 将标签放在中点沿法向量偏移0.5的位置
            m.move_to(midpoint + normal * 0.5)
            # 让R始终正向显示，不随半径旋转自身角度（如果需要随半径旋转，可以使用rotate）
            # 这里默认不旋转自身，只移动位置

        label_R.add_updater(update_label_R)
        
        # s标签：显示在x轴下方，(0,0)到(C.x,0)的中间
        label_s = MathTex("s").scale(1)
        
        def update_label_s(m):
            theta = angle_tracker.get_value()
            current_x = 5 * np.cos(theta)
            # 放在(0,0)到(current_x,0)的中点，y=-0.24
            m.move_to([current_x / 2, -0.24, 0])
            
        label_s.add_updater(update_label_s)

        # 根据角度追踪器更新 l1
        l1.add_updater(lambda m: m.put_start_and_end_on(
            origin_point,
            origin_point + np.array([
                5 * np.cos(angle_tracker.get_value()),
                5 * np.sin(angle_tracker.get_value()),
                0
            ])
        ))
        
        self.add(l1, label_R, label_s)
        
        # 目标x值
        x_step = 2.5 # 半径的一半
        
        # 计算对应于 x=2.5 的角度
        # x = r * cos(theta) => 2.5 = 5 * cos(theta) => cos(theta) = 0.5 => theta = PI/3 (60度)
        target_angle_1 = np.arccos(x_step / 5) 
        
        # 第一阶段：创建动态垂直线和水平线
        v_line = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())),
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * 5,
            color=WHITE,
            stroke_width=2
        ))
        
        h_line = always_redraw(lambda: Line(
            start=origin_point + UP * 5,
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * 5,
            color=WHITE,
            stroke_width=2
        ))
        
        self.add(v_line, h_line)
        
        # 第一阶段动画：旋转到 x=2.5 (角度从 PI/2 到 PI/3)
        self.play(
            angle_tracker.animate.set_value(target_angle_1),
            run_time=2,
            rate_func=linear
        )
        
        # 此时到达 x1 = 2.5，暂停
        # 1. 停止更新第一组线
        v_line.clear_updaters()
        h_line.clear_updaters()
        
        # 2. 停止更新s标签，使其停在原地
        label_s.clear_updaters()
        
        # 3. 等待1秒
        self.wait(1)
        
        # 4. 把(C.x,C.y)-(C.x,0)染成蓝色（临时线）
        # 此时 x=2.5, y = 5 * sin(PI/3) ≈ 4.33
        y1 = 5 * np.sin(target_angle_1)
        temp_blue_line = Line(
            start=[2.5, 0, 0],
            end=[2.5, y1, 0],
            color=BLUE,
            stroke_width=4
        )
        self.add(temp_blue_line)
        self.wait(1)
        # 5. 在n=2那一列显示根号R^2-(0s)^2 和 根号R^2-(1s)^2
        formula_1 = MathTex(r"\sqrt{R^2 - (0s)^2}")
        formula_2 = MathTex(r"\sqrt{R^2 - (1s)^2}")
        
        # n=2 在 [8, 5, 0]
        formula_1.next_to(n_label, DOWN)
        formula_2.next_to(formula_1, DOWN)
        
        self.play(
            Write(formula_1),
            Write(formula_2),
            run_time=1
        )
        
        # 6. 在s的原位置显示一个1.0s (动态变化)
        # 创建 DecimalNumber 和 's' 单位
        coeff_val = DecimalNumber(1.0, num_decimal_places=1, include_sign=False)
        unit_label = MathTex("s")
        # 将它们组合在一起
        moving_label = VGroup(coeff_val, unit_label)
        moving_label.arrange(RIGHT, buff=0.1)
        moving_label.move_to(label_s.get_center())
        
        # 定义动态更新函数
        def update_moving_label(m):
            theta = angle_tracker.get_value()
            current_x = 5 * np.cos(theta)
            # 计算系数：当前长度 / 2.5
            val = current_x / 2.5
            
            # 使用 math.floor 进行截断，保留1位小数
            # 例如 1.96 -> 1.9, 1.99 -> 1.9, 2.0 -> 2.0
            truncated_val = math.floor(val * 10) / 10
            
            # 更新数值
            coeff_val.set_value(truncated_val)
            
            # 保持 's' 在数值右侧
            unit_label.next_to(coeff_val, RIGHT, buff=0.1)
            
            # 更新位置：始终在 (0,0) 到 (current_x, 0) 的中点
            m.move_to([current_x / 2, -0.24, 0])
            
        moving_label.add_updater(update_moving_label)
        self.add(moving_label)
        
        # 注意：不要移除原来的 label_s，它留在原地作为参照
        
        # 8. 取消临时线的显示
        self.remove(temp_blue_line)
        
        # 第二阶段：创建第二组动态线
        # 第二个矩形的右边界随 C点移动，上边界固定在 y1
        # 垂直线：从 (x, 0) 到 (x, y1)
        v_line_2 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())),
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * y1,
            color=WHITE,
            stroke_width=2
        ))
        
        # 水平线：从 (2.5, y1) 到 (x, y1)
        # 注意：起始x坐标是上一阶段结束的x坐标 (2.5)
        h_line_2 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * 2.5 + UP * y1,
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * y1,
            color=WHITE,
            stroke_width=2
        ))
        
        self.add(v_line_2, h_line_2)
        
        # 第二阶段动画：继续旋转到底 (角度从 PI/3 到 0)
        self.play(
            angle_tracker.animate.set_value(0),
            run_time=3,
            rate_func=linear
        )
        
        # 停止更新第二组线
        v_line_2.clear_updaters()
        h_line_2.clear_updaters()
        moving_label.clear_updaters() # 停止动态标签
        
        # 等待几秒钟
        self.wait(1)
        
        # --- n=3 阶段 ---
        
        # 1. 清理 n=2 的元素
        # 移除之前的线段和标签
        self.remove(v_line, h_line, v_line_2, h_line_2, moving_label, label_R, label_s)
        
        # 更新 n=2 为 n=3
        n_label_3 = MathTex("n=3")
        n_label_3.move_to(n_label.get_center())
        n_label_3.scale(1.2)
        
        self.play(Transform(n_label, n_label_3))
        
        # 2. 重置半径到 PI/2
        angle_tracker.set_value(PI / 2)
        # 此时 l1 已经通过 updater 自动回到起始位置
        
        # 3. 设置 n=3 的步长
        # x_step = 5 / 3 ≈ 1.667
        x_step_3 = 5.0 / 3.0
        
        # 计算两个关键角度
        # x1 = 5/3 => cos(theta1) = 1/3 => theta1 = arccos(1/3)
        # x2 = 10/3 => cos(theta2) = 2/3 => theta2 = arccos(2/3)
        theta_1 = np.arccos(1/3) # 对应 x = 5/3
        theta_2 = np.arccos(2/3) # 对应 x = 10/3
        # 注意：实际上我们是从 x=0 开始增加 x
        # 第一阶段：x 从 0 到 5/3 (theta 从 PI/2 到 arccos(1/3))
        # 第二阶段：x 从 5/3 到 10/3 (theta 从 arccos(1/3) 到 arccos(2/3))
        # 第三阶段：x 从 10/3 到 5 (theta 从 arccos(2/3) 到 0)
        
        target_angle_1 = np.arccos(1/3)
        target_angle_2 = np.arccos(2/3)
        
        # 修正：x从左向右增加，对应角度从 PI/2 减小
        # x=0 -> theta=PI/2
        # x=1.67 (1s) -> theta = arccos(1.67/5) = arccos(1/3)
        # x=3.33 (2s) -> theta = arccos(3.33/5) = arccos(2/3)
        # x=5 (3s) -> theta = 0
        
        # 实际上 x 是 cos，所以
        # x1 = 5/3, cos(t1) = 1/3
        # x2 = 10/3, cos(t2) = 2/3
        
        # 4. 创建 n=3 的 s 标签
        # 这个标签只在第一个小矩形下方移动，之后不动
        label_s_3 = MathTex("s").scale(1)
        
        def update_label_s_3(m):
            theta = angle_tracker.get_value()
            current_x = 5 * np.cos(theta)
            
            # 如果 x 在第一个小矩形范围内 (0 到 5/3)
            if current_x <= x_step_3:
                m.move_to([current_x / 2, -0.24, 0])
            else:
                # 否则停在第一个小矩形中间
                m.move_to([x_step_3 / 2, -0.24, 0])
                
        label_s_3.add_updater(update_label_s_3)
        self.add(label_s_3)
        
        # 5. 动画过程 (连续，无停顿)
        
        # 第一个矩形
        v_line_3_1 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())),
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * 5,
            color=WHITE,
            stroke_width=2
        ))
        
        h_line_3_1 = always_redraw(lambda: Line(
            start=origin_point + UP * 5,
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * 5,
            color=WHITE,
            stroke_width=2
        ))
        
        self.add(v_line_3_1, h_line_3_1)
        
        # 动画 1: 0 -> x_step_3
        self.play(
            angle_tracker.animate.set_value(target_angle_1),
            run_time=1.5,
            rate_func=linear
        )
        
        # 固定第一组线
        v_line_3_1.clear_updaters()
        h_line_3_1.clear_updaters()
        
        # 记录 y1
        y1_3 = 5 * np.sin(target_angle_1)
        
        # 第二个矩形
        v_line_3_2 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())),
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * y1_3,
            color=WHITE,
            stroke_width=2
        ))
        
        h_line_3_2 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * x_step_3 + UP * y1_3,
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * y1_3,
            color=WHITE,
            stroke_width=2
        ))
        
        self.add(v_line_3_2, h_line_3_2)
        
        # 动画 2: x_step_3 -> 2*x_step_3
        self.play(
            angle_tracker.animate.set_value(target_angle_2),
            run_time=1.5,
            rate_func=linear
        )
        
        # 固定第二组线
        v_line_3_2.clear_updaters()
        h_line_3_2.clear_updaters()
        
        # 记录 y2
        y2_3 = 5 * np.sin(target_angle_2)
        
        # 第三个矩形
        v_line_3_3 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())),
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * y2_3,
            color=WHITE,
            stroke_width=2
        ))
        
        h_line_3_3 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (2 * x_step_3) + UP * y2_3,
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * y2_3,
            color=WHITE,
            stroke_width=2
        ))
        
        self.add(v_line_3_3, h_line_3_3)
        
        # 6. 准备公式根号R^2-(2s)^2
        formula_3 = MathTex(r"\sqrt{R^2 - (2s)^2}")
        formula_3.next_to(formula_2, DOWN, aligned_edge=LEFT)
        
        # 动画 3: 2*x_step_3 -> 5 (角度 -> 0)
        # 同时显示公式
        self.play(
            angle_tracker.animate.set_value(0),
            Write(formula_3),
            run_time=1.5,
            rate_func=linear
        )
        
        # 固定第三组线
        v_line_3_3.clear_updaters()
        h_line_3_3.clear_updaters()
        label_s_3.clear_updaters()
        
        self.wait(1)
        
        # --- n=4 阶段 ---
        
        # 1. 清理 n=3 的元素
        self.remove(v_line_3_1, h_line_3_1, v_line_3_2, h_line_3_2, v_line_3_3, h_line_3_3, label_s_3)
        
        # 更新 n=3 为 n=4
        n_label_4 = MathTex("n=4")
        n_label_4.move_to(n_label.get_center())
        n_label_4.scale(1.2)
        
        self.play(Transform(n_label, n_label_4))
        
        # 2. 重置半径到 PI/2
        angle_tracker.set_value(PI / 2)
        
        # 3. 设置 n=4 的步长
        # x_step = 5 / 4 = 1.25
        x_step_4 = 5.0 / 4.0
        
        # 关键角度
        target_angle_1 = np.arccos(1/4)
        target_angle_2 = np.arccos(2/4)
        target_angle_3 = np.arccos(3/4)
        
        # 4. 创建 n=4 的 s 标签
        # 同样只在第一个小矩形下方移动
        label_s_4 = MathTex("s").scale(1)
        
        def update_label_s_4(m):
            theta = angle_tracker.get_value()
            current_x = 5 * np.cos(theta)
            
            if current_x <= x_step_4:
                m.move_to([current_x / 2, -0.24, 0])
            else:
                m.move_to([x_step_4 / 2, -0.24, 0])
                
        label_s_4.add_updater(update_label_s_4)
        self.add(label_s_4)
        
        # 5. 动画过程 (连续)
        
        # 矩形 1
        v_line_4_1 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())),
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * 5,
            color=WHITE,
            stroke_width=2
        ))
        
        h_line_4_1 = always_redraw(lambda: Line(
            start=origin_point + UP * 5,
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * 5,
            color=WHITE,
            stroke_width=2
        ))
        
        self.add(v_line_4_1, h_line_4_1)
        
        self.play(
            angle_tracker.animate.set_value(target_angle_1),
            run_time=1,
            rate_func=linear
        )
        
        v_line_4_1.clear_updaters()
        h_line_4_1.clear_updaters()
        
        y1_4 = 5 * np.sin(target_angle_1)
        
        # 矩形 2
        v_line_4_2 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())),
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * y1_4,
            color=WHITE,
            stroke_width=2
        ))
        
        h_line_4_2 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * x_step_4 + UP * y1_4,
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * y1_4,
            color=WHITE,
            stroke_width=2
        ))
        
        self.add(v_line_4_2, h_line_4_2)
        
        self.play(
            angle_tracker.animate.set_value(target_angle_2),
            run_time=1,
            rate_func=linear
        )
        
        v_line_4_2.clear_updaters()
        h_line_4_2.clear_updaters()
        
        y2_4 = 5 * np.sin(target_angle_2)
        
        # 矩形 3
        v_line_4_3 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())),
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * y2_4,
            color=WHITE,
            stroke_width=2
        ))
        
        h_line_4_3 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (2 * x_step_4) + UP * y2_4,
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * y2_4,
            color=WHITE,
            stroke_width=2
        ))
        
        self.add(v_line_4_3, h_line_4_3)
        
        self.play(
            angle_tracker.animate.set_value(target_angle_3),
            run_time=1,
            rate_func=linear
        )
        
        v_line_4_3.clear_updaters()
        h_line_4_3.clear_updaters()
        
        y3_4 = 5 * np.sin(target_angle_3)
        
        # 矩形 4
        v_line_4_4 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())),
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * y3_4,
            color=WHITE,
            stroke_width=2
        ))
        
        h_line_4_4 = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (3 * x_step_4) + UP * y3_4,
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * y3_4,
            color=WHITE,
            stroke_width=2
        ))
        
        self.add(v_line_4_4, h_line_4_4)
        
        # 6. 准备公式根号R^2-(3s)^2
        formula_4 = MathTex(r"\sqrt{R^2 - (3s)^2}")
        formula_4.next_to(formula_3, DOWN, aligned_edge=LEFT)
        
        # 动画 4: 3*x_step_4 -> 5 (角度 -> 0)
        # 同时显示公式
        self.play(
            angle_tracker.animate.set_value(0),
            Write(formula_4),
            run_time=1,
            rate_func=linear
        )
        
        # 固定第四组线
        v_line_4_4.clear_updaters()
        h_line_4_4.clear_updaters()
        label_s_4.clear_updaters()
        
        self.wait(1)
        
        # --- n=n 阶段 ---
        
        # 1. 把 n=4 替换为 n
        n_label_n = MathTex("n")
        n_label_n.move_to(n_label.get_center())
        n_label_n.scale(1.2)
        
        self.play(Transform(n_label, n_label_n))
        
        # 2. 把根号下R^2-(3s)^2 替换成竖着的 ···
        dots = MathTex(r"\vdots")
        # 将省略号放在 formula_3 下方，并居中对齐
        dots.next_to(formula_3, DOWN)
        
        self.play(ReplacementTransform(formula_4, dots))
        
        # 3. 在 ··· 下方添加 根号R^2-((n-1)s)^2
        formula_final = MathTex(r"\sqrt{R^2 - ((n-1)s)^2}")
        formula_final.next_to(dots, DOWN, aligned_edge=LEFT)
        # 对齐到 formula_3 的左边
        formula_final.align_to(formula_3, LEFT)
        
        self.play(Write(formula_final))
        
        self.wait(2)
        
        # --- n 增加动画 (n=4 -> n=5 -> n=6) ---
        # 1. 整理当前的 n=4 线条到一个 VGroup 中
        # 注意：之前的线条是 always_redraw 生成的，已经 clear_updaters 了，所以它们是普通的 Mobject
        current_rects = VGroup(
            v_line_4_1, h_line_4_1,
            v_line_4_2, h_line_4_2,
            v_line_4_3, h_line_4_3,
            v_line_4_4, h_line_4_4
        )
        
        # 2. 定义生成目标 VGroup 的函数
        def create_n_rects_group(n):
            group = VGroup()
            dx = 5.0 / n
            for i in range(n):
                # 左端点 x
                x_left = i * dx
                x_right = (i + 1) * dx
                height = np.sqrt(25 - x_left**2)
                
                # 右竖线
                v_line = Line(
                    [x_right, 0, 0], 
                    [x_right, height, 0], 
                    color=WHITE, 
                    stroke_width=2
                )
                # 顶横线
                h_line = Line(
                    [x_left, height, 0], 
                    [x_right, height, 0], 
                    color=WHITE, 
                    stroke_width=2
                )
                group.add(v_line, h_line)
            return group

        # 3. 创建 n=5 的组
        rects_n5 = create_n_rects_group(5)
        
        # 4. 变换 n=4 -> n=5
        # 更新 s 标签位置
        # n=5 时，s 应该在 x=0 到 x=1 (5/5) 之间
        # n=4 时，s 在 x=0 到 x=1.25 (5/4) 之间，位置在 1.25/2 = 0.625
        # n=5 时，位置在 1.0/2 = 0.5
        
        self.play(
            ReplacementTransform(current_rects, rects_n5),
            label_s_4.animate.move_to([0.5, -0.24, 0]),
            run_time=1.5
        )
        
        self.wait(0.5)
        
        # 5. 创建 n=6 的组
        rects_n6 = create_n_rects_group(6)
        
        # 6. 变换 n=5 -> n=6
        # n=6 时，dx = 5/6 ≈ 0.833, s 位置在 0.4166
        self.play(
            ReplacementTransform(rects_n5, rects_n6),
            label_s_4.animate.move_to([(5.0/6.0)/2, -0.24, 0]),
            run_time=1.5
        )
        
        self.wait(0.5)
        
        # 7. 创建 n=16 的组
        rects_n16 = create_n_rects_group(16)
        
        # 8. 变换 n=6 -> n=16
        # n=16 时，dx = 5/16 = 0.3125, s 位置在 0.15625
        self.play(
            ReplacementTransform(rects_n6, rects_n16),
            label_s_4.animate.move_to([(5.0/16.0)/2, -0.24, 0]),
            run_time=1.5
        )
        
        self.wait(0.5)
        
        # 9. 创建 n=32 的组
        rects_n32 = create_n_rects_group(32)
        
        # 10. 变换 n=16 -> n=32
        # n=32 时，dx = 5/32 = 0.15625, s 位置在 0.078125
        self.play(
            ReplacementTransform(rects_n16, rects_n32),
            label_s_4.animate.move_to([(5.0/32.0)/2, -0.24, 0]),
            run_time=1.5
        )
        
        self.wait(1)
        
        # --- 最终阶段：n→∞ 和 面积填充 ---
        
        # 1. FadeOut 左侧的 s 标签和 32 组矩形边
        self.play(
            FadeOut(label_s_4),
            FadeOut(rects_n32),
            run_time=1
        )
        
        # 2. 右侧 n 变成 n→∞
        n_label_infinity = MathTex(r"n \to \infty")
        n_label_infinity.move_to(n_label.get_center())
        n_label_infinity.scale(1.2)
        
        self.play(Transform(n_label, n_label_infinity))
        
        # 3. 重置半径到 PI/2 (垂直向上)
        angle_tracker.set_value(PI / 2)
        
        # 4. 创建填充区域（曲线下方的积分区域）
        # 区域由：y轴(x=0)、x轴(y=0)、圆弧 y=sqrt(R^2-x^2)、以及当前x处的垂直线围成
        
        def get_under_curve_points(x_end, radius=5, num_points=30):
            """生成曲线下方面积的顶点列表，从 x=0 到 x=x_end"""
            points = [[0, 0, 0]]  # 原点
            # 沿x轴从0到x_end
            for i in range(num_points + 1):
                x = x_end * (i / num_points)
                y = np.sqrt(radius**2 - x**2) if x <= radius else 0
                points.append([x, y, 0])
            # 沿垂直线下来到x轴
            points.append([x_end, 0, 0])
            points.append([0, 0, 0])  # 回到原点闭合
            return points
        
        # 初始状态：x=0，退化的区域
        fill_area = Polygon(
            *get_under_curve_points(0),
            fill_color=WHITE,
            fill_opacity=0.28,
            stroke_width=0
        )
        self.add(fill_area)
        
        # 5. 创建半径线
        radius_line = Line(
            [0, 0, 0],
            [0, 5, 0],
            color=WHITE,
            stroke_width=3
        )
        
        # 添加updater使半径线跟随角度
        def update_radius(m):
            theta = angle_tracker.get_value()
            x = 5 * np.cos(theta)
            y = 5 * np.sin(theta)
            m.put_start_and_end_on([0, 0, 0], [x, y, 0])
        
        radius_line.add_updater(update_radius)
        self.add(radius_line)
        
        # 6. 添加updater使填充区域跟随角度变化（曲线下方面积）
        def update_fill_area(m):
            theta = angle_tracker.get_value()
            x_end = 5 * np.cos(theta)  # 当前x坐标
            points = get_under_curve_points(x_end)
            m.set_points_as_corners(points)
        
        fill_area.add_updater(update_fill_area)
        
        # 7. 动画：半径从 PI/2 旋转到 0，同时填充区域展开
        self.play(
            angle_tracker.animate.set_value(0),
            run_time=3,
            rate_func=linear
        )
        
        # 停止更新
        radius_line.clear_updaters()
        fill_area.clear_updaters()
        
        self.wait(2)