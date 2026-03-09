from manim import *
import numpy as np

class PolygonLimit(ThreeDScene):
    def construct(self):
        # 1. 基础设置
        self.camera.background_color = "#16161d"
        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)
        self.move_camera(phi=70 * DEGREES, theta=315 * DEGREES, gamma=0 * DEGREES, run_time=1)
        
        radius = 1.5
        cylinder_height = 4
        bottom_center = IN * 2
        top_center = OUT * 2
        
        # 隐藏基础圆环
        bottom_circle = Circle(radius=radius, color=WHITE, stroke_opacity=0).move_to(bottom_center)
        top_circle = Circle(radius=radius, color=WHITE, stroke_opacity=0).move_to(top_center)
        self.add(bottom_circle, top_circle)
        
        # 定义初始角度 (n=3)
        angles = [90 * DEGREES, 210 * DEGREES, 330 * DEGREES]
        
        # 左上角同步视图 (2D)
        # 使用 fixed_in_frame_mobjects 
        # 但我们需要 2D 视图随 3D 变化而变化。
        # 简单方法：在 3D 场景中创建一个远离中心的 2D 平面?
        # 或者使用 Manim 的多重场景? (复杂)
        # 或者使用 always_redraw 在固定位置绘制 2D 图形。
        
        # 定义 2D 视图的位置和大小 (屏幕坐标)
        # config.frame_width 默认 14.22
        # 左上角大概是 (-6, 3, 0)
        # 调整到屏幕左侧中央: Y 坐标改为 0
        view_2d_center = np.array([-5.5, 0, 0])
        view_2d_radius = 1.0
        
        # 创建 2D 圆环 (隐藏)
        # 注意：要在 3D 场景中保持 2D 效果，需要让它始终面向摄像机
        # 或者我们可以把它作为 overlay 添加到 self.add_fixed_in_frame_mobjects
        # 这样它就不会旋转了。
        
        view_2d_dots = [] # 存储 2D 视图中的点
        
        # 初始化 2D 视图的点 (n=3)
        # 我们需要一个独立的点列表来追踪 2D 视图的状态
        # 它的状态变化必须与 3D 循环同步
        
        # 初始化 2D 点位置 (基于角度)
        def get_2d_point(angle):
            return view_2d_center + np.array([np.cos(angle), np.sin(angle), 0]) * view_2d_radius

        for a in angles:
            d = Dot(get_2d_point(a), radius=0) # 隐藏点
            view_2d_dots.append(d)
            self.add_fixed_in_frame_mobjects(d) # 固定在屏幕上
            
        # 2D 连线逻辑
        # 我们需要一种方法来连接这些固定点
        # Line 默认是 3D 的。如果点是 fixed_in_frame，线也需要 add_fixed_in_frame_mobjects
        
        def create_2d_line(d1, d2):
            l = always_redraw(lambda: Line(d1.get_center(), d2.get_center(), color=WHITE, stroke_width=2))
            self.add_fixed_in_frame_mobjects(l)
            return l

        view_2d_lines = VGroup() # 只是一个容器，不直接 add 到场景
        # 初始三角形连线
        create_2d_line(view_2d_dots[0], view_2d_dots[1])
        create_2d_line(view_2d_dots[1], view_2d_dots[2])
        create_2d_line(view_2d_dots[2], view_2d_dots[0])
        
        # 2. 初始状态：内接三角形 (n=3)
        current_n = 3
        # angles 已经在上面定义了
        
        # 添加右侧 1/3 文字
        # 屏幕右侧中央: RIGHT * 5?
        ratio_text = MathTex(r"\frac{1}{3}", color=WHITE, font_size=60)
        # 固定在屏幕上
        ratio_text.to_edge(RIGHT, buff=1.0)
        self.add_fixed_in_frame_mobjects(ratio_text)
        
        bottom_dots = []
        top_dots = []
        
        for a in angles:
            b_p = bottom_circle.point_at_angle(a)
            t_p = top_circle.point_at_angle(a)
            bottom_dots.append(Dot(b_p, radius=0))
            top_dots.append(Dot(t_p, radius=0))
        
        # 3. 三棱锥生成逻辑
        # 顶点：top_dots[0] (顶面圆上的定点)
        # 底面：由 bottom_dots 组成的三角形分割
        
        def create_dynamic_line(d1, d2):
            return always_redraw(lambda: Line(d1.get_center(), d2.get_center(), color=WHITE, stroke_width=2))

        # 初始棱柱框架连线
        lines = VGroup()
        # 底面
        lines.add(create_dynamic_line(bottom_dots[0], bottom_dots[1]))
        lines.add(create_dynamic_line(bottom_dots[1], bottom_dots[2]))
        lines.add(create_dynamic_line(bottom_dots[2], bottom_dots[0]))
        # 顶面
        lines.add(create_dynamic_line(top_dots[0], top_dots[1]))
        lines.add(create_dynamic_line(top_dots[1], top_dots[2]))
        lines.add(create_dynamic_line(top_dots[2], top_dots[0]))
        # 侧棱
        side_lines = VGroup()
        for i in range(3):
            side_lines.add(create_dynamic_line(bottom_dots[i], top_dots[i]))
        lines.add(side_lines)
        self.add(lines)

        # 创建动态三棱锥
        # 初始有一个三棱锥：顶点 P0_top, 底面 P0_bot-P1_bot-P2_bot
        # 注意：这里我们展示的是圆锥逼近。
        # 圆锥顶点是 top_dots[0] (定点)
        # 圆锥底面是 bottom_circle
        # 对应的内接棱锥体积：顶点 P0_top, 底面多边形(P0_bot...Pn_bot)
        # 这个大棱锥可以被分割为多个小三棱锥，共享顶点 P0_top
        
        # 初始状态下 (n=3), 只有一个三棱锥? 
        # 不，底面是三角形 P0-P1-P2. 
        # 顶点是 P0_top.
        # 所以这本身就是一个三棱锥 (四面体).
        
        # 为了更清晰，我们用 always_redraw 绘制填充面
        pyramids = VGroup()
        
        def create_pyramid_face(p_top, p1_bot, p2_bot):
            # 这是一个三棱锥的一个侧面 (在内部)
            # 或者我们直接画整个三棱锥的各个面
            # 这里我们只画"分割单元"
            # 每一个分割单元是一个三棱锥：顶点 P0_top，底面三角形 (P0_bot, Pi_bot, Pi+1_bot)
            # 对于 n=3 (P0, P1, P2): 单元是 P0_top - (P0_bot, P1_bot, P2_bot)?
            # 不，多边形分割通常是以 P0_bot 为中心，连接 Pi, Pi+1.
            # 这样底面三角形被分割为 (P0, P1, P2) -> 只有一个三角形，如果 n=3.
            # 如果 n=4 (P0, P1, P2, P3): 底面分割为 (P0, P1, P2) 和 (P0, P2, P3).
            # 对应的三棱锥是: V-P0-P1-P2 和 V-P0-P2-P3.
            
            return always_redraw(lambda: VGroup(
                # 侧面 1: V-P1-P2 (这也是外部表面的一部分，如果不考虑侧棱柱面)
                # 侧面 2: V-P0-P1 (内部切面)
                # 侧面 3: V-P0-P2 (内部切面)
                # 底面: P0-P1-P2 (底面多边形的一部分)
                Polygon(p_top.get_center(), p1_bot.get_center(), p2_bot.get_center(), 
                        color=BLUE, fill_opacity=0.3, stroke_width=0),
                Polygon(p_top.get_center(), p1_bot.get_center(), p2_bot.get_center(), 
                        color=BLUE, fill_opacity=0.3, stroke_width=0),
                Polygon(p_top.get_center(), p1_bot.get_center(), p2_bot.get_center(), 
                        color=BLUE, fill_opacity=0.3, stroke_width=0),
                Polygon(p0_bot.get_center(), p1_bot.get_center(), p2_bot.get_center(), 
                        color=BLUE, fill_opacity=0.3, stroke_width=0)
            ))
            
        # P0_bot 是底面定点
        p0_bot = bottom_dots[0]
        # P0_top 是圆锥顶点
        p0_top = top_dots[0]
        
        # 初始 n=3, 只有一个单元: V-P0-P1-P2 (注意 P0_bot 也是底面三角形的一个顶点)
        # 实际上底面三角形就是 P0-P1-P2. 
        # 所以这就是一个三棱锥.
        
        # 为了通用性，我们根据底面三角形分割来生成三棱锥
        # 初始列表中的点是 P0, P1, P2.
        # 分割出的三角形是 (P0, P1, P2).
        
        # 创建初始的三棱锥
        # 注意：create_pyramid_face 需要 p1, p2. 
        # 对于第一个三角形，它是 (P0, P1, P2).
        # p1=bottom_dots[1], p2=bottom_dots[2].
        
        pyr_1 = create_pyramid_face(p0_top, bottom_dots[1], bottom_dots[2])
        pyramids.add(pyr_1)
        self.add(pyramids)
        
        self.wait(1)
        
        # 4. 循环 n 从 3 到 16
        target_n_limit = 24
        
        for next_n in range(4, target_n_limit + 1):
            # Step 1: 生成新点
            last_bottom_dot = bottom_dots[-1]
            last_top_dot = top_dots[-1]
            
            spawn_pos_b = last_bottom_dot.get_center()
            spawn_pos_t = last_top_dot.get_center()
            
            new_bottom_dot = Dot(spawn_pos_b, radius=0)
            new_top_dot = Dot(spawn_pos_t, radius=0)
            
            # Step 1.5: 生成 2D 视图的新点
            # 2D 视图的新点也应该从最后一个点的位置生成
            last_2d_dot = view_2d_dots[-1]
            spawn_pos_2d = last_2d_dot.get_center()
            new_2d_dot = Dot(spawn_pos_2d, radius=0)
            self.add_fixed_in_frame_mobjects(new_2d_dot)
            
            # Step 2: 连接新线 (框架)
            new_lines = VGroup()
            new_lines.add(create_dynamic_line(new_bottom_dot, last_bottom_dot))
            new_lines.add(create_dynamic_line(new_bottom_dot, bottom_dots[0]))
            new_lines.add(create_dynamic_line(new_top_dot, last_top_dot))
            new_lines.add(create_dynamic_line(new_top_dot, top_dots[0]))
            new_lines.add(create_dynamic_line(new_bottom_dot, new_top_dot))
            
            # Step 2.1: 连接 2D 视图的新线
            # 2D 视图逻辑：全连接？还是只连两边？
            # "去掉圆环显示，只展示多边形动画"
            # 之前的 2D 逻辑是：新点连接 P_last 和 P0
            create_2d_line(new_2d_dot, last_2d_dot)
            create_2d_line(new_2d_dot, view_2d_dots[0])
            
            # Step 2.5: 生成新的三棱锥单元
            # 新的底面三角形是 (P0, P_last, P_new)
            # 对应的三棱锥顶点是 P0_top
            # 注意参数：p1=last_bottom_dot, p2=new_bottom_dot
            new_pyr = create_pyramid_face(p0_top, last_bottom_dot, new_bottom_dot)
            
            # 更新列表
            bottom_dots.append(new_bottom_dot)
            top_dots.append(new_top_dot)
            view_2d_dots.append(new_2d_dot)
            
            # 文字闪烁黄色
            self.play(
                Create(new_lines), 
                FadeIn(new_pyr), 
                ratio_text.animate.set_color(YELLOW), 
                run_time=0.5
            )
            # 文字变回白色
            self.play(ratio_text.animate.set_color(WHITE), run_time=0.25)
            
            lines.add(new_lines)
            pyramids.add(new_pyr)
            
            # Step 3: 移动所有点
            animations = []
            
            for k in range(next_n):
                target_angle = 90 * DEGREES + k * (360 * DEGREES / next_n)
                if k < next_n - 1:
                    start_a = 90 * DEGREES + k * (360 * DEGREES / (next_n - 1))
                else:
                    start_a = 90 * DEGREES + (next_n - 2) * (360 * DEGREES / (next_n - 1))
                
                angle_diff = target_angle - start_a
                
                if abs(angle_diff) > 1e-6:
                    # 3D 移动
                    arc_b = Arc(radius=radius, start_angle=start_a, angle=angle_diff, arc_center=bottom_center)
                    animations.append(MoveAlongPath(bottom_dots[k], arc_b))
                    
                    arc_t = Arc(radius=radius, start_angle=start_a, angle=angle_diff, arc_center=top_center)
                    animations.append(MoveAlongPath(top_dots[k], arc_t))
                    
                    # 2D 移动 (同步)
                    # 2D 视图中的点也需要沿圆周移动
                    # 使用 2D 圆心和半径
                    # 注意：MoveAlongPath 在 fixed_in_frame 中可能需要特殊处理
                    # 但 Arc 本身是 3D 的。如果点是 fixed_in_frame，它的位置是屏幕坐标。
                    # 我们可以创建一个位于 Z=0 的 Arc，然后直接移动点。
                    # 因为 view_2d_center 在 Z=0，所以 Arc 也在 Z=0 平面。
                    arc_2d = Arc(radius=view_2d_radius, start_angle=start_a, angle=angle_diff, arc_center=view_2d_center)
                    # 由于 view_2d_dots[k] 是 fixed_in_frame，它的运动会自动更新屏幕位置
                    animations.append(MoveAlongPath(view_2d_dots[k], arc_2d))
            
            self.play(*animations, run_time=1.5)
            self.wait(0.5)
            
        # 5. 跳转到 n=500 (逼近圆柱/圆锥)
        self.wait(1)
        
        # 生成高精度模型 bubu
        high_n = 60

        classic_blues = [BLUE_D, BLUE_E]

        smooth_cylinder = Cylinder(
            radius=radius,
            height=cylinder_height,
            direction=OUT,
            resolution=(high_n, high_n),
            checkerboard_colors=classic_blues,
            fill_opacity=0.75,
            stroke_width=0.3,
            stroke_opacity=0.35,
            stroke_color=BLUE_E,
        ).move_to(ORIGIN)

        cylinder_frame = VGroup(smooth_cylinder)

        right_cone = Cone(
            base_radius=radius,
            height=cylinder_height,
            direction=OUT,
            show_base=False,
            resolution=(high_n, high_n),
            checkerboard_colors=classic_blues,
            fill_opacity=0.85,
            stroke_width=0.3,
            stroke_opacity=0.35,
            stroke_color=BLUE_E,
        ).move_to(ORIGIN)

        shear_k = radius / cylinder_height
        oblique_cone = right_cone.copy()
        oblique_cone.apply_matrix(np.array([[1, 0, 0], [0, 1, shear_k], [0, 0, 1]]))
        oblique_cone.shift(UP * (shear_k * cylinder_height / 2))
        
        # 显示高精度模型 (叠加在旧模型上)
        self.play(FadeIn(cylinder_frame), FadeIn(oblique_cone))
        self.wait(0.5)
        
        # 此时大约是动画结束阶段，移除 2D 视图和 1/3 文字 (FadeOut)
        # 通过 FadeOut 移除所有 fixed mobjects
        self.play(
            *[FadeOut(m) for m in self.camera.fixed_in_frame_mobjects],
            run_time=1
        )
        
        # 彻底从列表中移除
        for m in list(self.camera.fixed_in_frame_mobjects):
            self.remove_fixed_in_frame_mobjects(m)
            
        # 清除旧对象 (现在可以安全移除 n=16 的对象了，实现了无缝衔接)
        # 注意：由于我们在循环中使用了 Create/FadeIn，子对象被直接添加到了场景中
        # 仅仅移除容器 lines/pyramids 是不够的，必须移除它们包含的所有子对象
        self.remove(lines, pyramids)
        self.remove(*lines)
        self.remove(*pyramids)
        
        # 清除 2D 视图对象
        # 已经在上面通过遍历 self.camera.fixed_in_frame_mobjects 移除了
        # 下面的代码是多余的，但为了保险可以保留或注释
        # for d in view_2d_dots: self.remove_fixed_in_frame_mobjects(d)
        
        # for m in list(self.camera.fixed_in_frame_mobjects):
        #    self.remove_fixed_in_frame_mobjects(m)
            
        for d in bottom_dots: self.remove(d)
        for d in top_dots: self.remove(d)
        
        # 还要确保移除初始的圆环（虽然是透明的）
        self.remove(bottom_circle, top_circle)
        
        # 6. 分离：双向移动
        shift_amount = 3.5
        
        self.play(
            oblique_cone.animate.shift(LEFT * shift_amount),
            cylinder_frame.animate.shift(RIGHT * shift_amount),
            run_time=2
        )
        self.wait(0.5)
        
        # 7. 变形：斜锥 → 正锥 (Right Cone)
        right_cone_target = right_cone.copy().shift(LEFT * shift_amount)
        self.play(Transform(oblique_cone, right_cone_target), run_time=2)
        
        # 摄像机转正
        # 用户指定 theta = 270 度 (-90度)
        self.move_camera(phi=75 * DEGREES, theta=270 * DEGREES, run_time=2)
        
        # 8. 显示文字 = 1/3
        # 文字位置：屏幕中央，即原点上方
        text = MathTex(r"= \frac{1}{3}", color=GOLD, font_size=72)
        
        # 调整文字朝向
        # 摄像机现在是 theta=270 (-90, Y 轴负方向)
        # 默认文字面向 Z+ (OUT).
        # 如果 rotate(90, RIGHT)，它竖立后面向 Y- (270).
        # 这正好对准摄像机！
        
        text.rotate(90 * DEGREES, axis=RIGHT)
        # 不需要 rotate(OUT) 了，因为 270 就是 Y 轴负方向
        
        text.move_to(ORIGIN) 
        
        self.play(Write(text))
        self.wait(2)
