from manim import *
import random

class WallisProductScene(MovingCameraScene):
    def construct(self):
        self.camera.background_color = "#16161d"
        # 0. 辅助函数与常量定义
        odd_hex = "FF8000"
        even_hex = "58C4DD"
        symbol_hex = "FFFFFF"
        
        my_template = TexTemplate()
        my_template.add_to_preamble(r"\usepackage{xcolor}")
        my_template.add_to_preamble(fr"\definecolor{{oddcolor}}{{HTML}}{{{odd_hex}}}")
        my_template.add_to_preamble(fr"\definecolor{{evencolor}}{{HTML}}{{{even_hex}}}")
        my_template.add_to_preamble(fr"\definecolor{{symbolcolor}}{{HTML}}{{{symbol_hex}}}")
        
        ODD_COLOR = ORANGE
        EVEN_COLOR = BLUE
        SYMBOL_COLOR = WHITE
        RECT_COLOR = BLUE_C 
        
        RECT_HEIGHT = 6.0 

        def colored_tex(content, color_name="evencolor"):
            return fr"\textcolor{{{color_name}}}{{{content}}}"
            
        def get_term_tex_string(n):
            numer_val = 2 * n
            denom1_val = 2 * n - 1
            denom2_val = 2 * n + 1
            
            numer_str = colored_tex(f"{numer_val}", "evencolor")
            denom1_str = colored_tex(f"{denom1_val}", "oddcolor")
            denom2_str = colored_tex(f"{denom2_val}", "oddcolor")
            times = colored_tex(r"\times", "symbolcolor")
            
            return fr"{times} \frac{{{numer_str} {times} {numer_str}}}{{{denom1_str} {times} {denom2_str}}}"

        def get_generic_term_tex():
            times = colored_tex(r"\times", "symbolcolor")
            c_2n = colored_tex("2n", "evencolor")
            c_1 = colored_tex("1", "oddcolor")
            c_minus = colored_tex("-", "symbolcolor")
            c_plus = colored_tex("+", "symbolcolor")
            c_lparen = colored_tex("(", "symbolcolor")
            c_rparen = colored_tex(")", "symbolcolor")
            
            denom1 = fr"{c_lparen}{c_2n}{c_minus}{c_1}{c_rparen}"
            denom2 = fr"{c_lparen}{c_2n}{c_plus}{c_1}{c_rparen}"
            
            return fr"{times} \frac{{{c_2n} {times} {c_2n}}}{{{denom1} {denom2}}}"

        # ---------------------------------------------------------
        # 1. 预计算所有项以确定墙的位置和矩形宽度
        # ---------------------------------------------------------
        
        start_pos = ORIGIN 
        current_width = 0.0
        
        # 第一项
        n1_numer = 2
        n1_denom1 = 1
        n1_denom2 = 3
        t_numer = colored_tex(f"{n1_numer}", "evencolor")
        t_denom1 = colored_tex(f"{n1_denom1}", "oddcolor")
        t_denom2 = colored_tex(f"{n1_denom2}", "oddcolor")
        t_times = colored_tex(r"\times", "symbolcolor")
        term1_tex = fr"\frac{{{t_numer} {t_times} {t_numer}}}{{{t_denom1} {t_times} {t_denom2}}}"
        
        temp_term1 = MathTex(term1_tex, tex_template=my_template).scale(1.5)
        current_width += temp_term1.width
        
        total_terms = 100
        buff = 0.2
        
        # n=2 到 100
        for n in range(2, total_terms + 1):
            tex_str = get_term_tex_string(n)
            temp_term = MathTex(tex_str, tex_template=my_template).scale(1.5)
            current_width += buff + temp_term.width
            
        # 省略号 1
        temp_el1 = MathTex(r"\times \cdots").scale(1.5)
        current_width += buff + temp_el1.width
        
        # 通项
        temp_generic = MathTex(get_generic_term_tex(), tex_template=my_template).scale(1.5)
        current_width += buff + temp_generic.width
        
        # 省略号 2
        temp_el2 = MathTex(r"\times \cdots").scale(1.5)
        current_width += buff + temp_el2.width
        
        formula_total_width = current_width
        
        frame_width = self.camera.frame_width
        
        wall_x = -temp_term1.width/2 + formula_total_width + 1.0
        
        rect_start_x = -frame_width/2 * 0.9
        rect_width = wall_x - rect_start_x
        
        # ---------------------------------------------------------
        # 2. 场景构建
        # ---------------------------------------------------------
        
        title = Tex(r"Rational Numbers $\mathbb{Q}$", color=BLUE).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        
        rect_top = Line(
            start=np.array([rect_start_x, RECT_HEIGHT/2, 0]),
            end=np.array([wall_x, RECT_HEIGHT/2, 0]), 
            color=RECT_COLOR, stroke_width=4
        )
        rect_bottom = Line(
            start=np.array([rect_start_x, -RECT_HEIGHT/2, 0]),
            end=np.array([wall_x, -RECT_HEIGHT/2, 0]),
            color=RECT_COLOR, stroke_width=4
        )
        rect_left = Line(
            start=rect_top.get_start(),
            end=rect_bottom.get_start(),
            color=RECT_COLOR, stroke_width=4
        )
        
        rect_right_top = Line(start=[wall_x, RECT_HEIGHT/6, 0], end=[wall_x, RECT_HEIGHT/2, 0], color=RECT_COLOR, stroke_width=4)
        rect_right_mid = Line(start=[wall_x, -RECT_HEIGHT/6, 0], end=[wall_x, RECT_HEIGHT/6, 0], color=RECT_COLOR, stroke_width=4)
        rect_right_bot = Line(start=[wall_x, -RECT_HEIGHT/2, 0], end=[wall_x, -RECT_HEIGHT/6, 0], color=RECT_COLOR, stroke_width=4)
        
        rect_group = VGroup(rect_left, rect_top, rect_bottom, rect_right_top, rect_right_mid, rect_right_bot)
        
        rect_fill = Rectangle(
            width=rect_width, 
            height=RECT_HEIGHT,
            color=RECT_COLOR,
            fill_opacity=0
        )
        rect_fill.move_to(np.array([(rect_start_x + wall_x)/2, 0, 0]))
        rect_fill.set_stroke(width=0)
        
        self.play(Create(rect_group), run_time=1.0)
        
        self.wait(0.5)
        self.play(
            title.animate.scale(0.5).move_to(rect_fill.get_left() + RIGHT * 2).set_opacity(0),
            rect_fill.animate.set_fill(RECT_COLOR, opacity=0.2),
            run_time=1.5
        )
        self.remove(title)
        self.add(rect_fill, rect_group)
        
        # ---------------------------------------------------------
        # 3. 公式渲染与镜头移动
        # ---------------------------------------------------------
        
        terms = VGroup()
        
        term1 = temp_term1.copy() 
        term1.move_to(ORIGIN)
        
        terms.add(term1)
        self.play(Write(term1), run_time=1.0)
        
        # 匀速参数
        run_time_per_term = 0.5 
        
        last_term = term1
        
        camera_right_edge_world = self.camera.frame.get_right()[0]
        camera_moving = False
        
        # n=2 到 100
        for n in range(2, total_terms + 1):
            term_tex = get_term_tex_string(n)
            new_term = MathTex(term_tex, tex_template=my_template).scale(1.5)
            new_term.next_to(last_term, RIGHT, buff=0.2)
            
            current_formula_right = new_term.get_right()[0]
            camera_right_edge_world = self.camera.frame.get_right()[0]
            
            shift_vec = np.array([0,0,0])
            
            # 如果新项画出来会接近或超过屏幕右边 (留1.0 buffer)
            if current_formula_right > camera_right_edge_world - 1.0:
                if not camera_moving:
                    camera_moving = True
                
                move_x = current_formula_right - (camera_right_edge_world - 1.0)
                if move_x < 0: move_x = 0
                shift_vec = np.array([move_x, 0, 0])
            
            self.play(
                Write(new_term),
                self.camera.frame.animate.shift(shift_vec),
                run_time=run_time_per_term,
                rate_func=linear
            )
            
            # 视锥剔除
            if n % 10 == 0:
                camera_left = self.camera.frame.get_left()[0]
                for t in terms:
                    if t.get_right()[0] < camera_left - 1.0:
                        self.remove(t)
            
            last_term = new_term
            terms.add(new_term)
            
        # 计算基础速度 (用于保持后续一致性)
        # 速度 = (宽度 + buff) / 时间
        # 使用最后一项作为参考
        base_speed = (last_term.width + 0.2) / run_time_per_term
            
        # ---------------------------------------------------------
        # 4. 省略号与通项
        # ---------------------------------------------------------
        
        def add_following_term(term_obj, prev_term):
            term_obj.next_to(prev_term, RIGHT, buff=0.2)
            current_right = term_obj.get_right()[0]
            cam_right = self.camera.frame.get_right()[0]
            
            shift = np.array([0,0,0])
            if current_right > cam_right - 1.0:
                 move_x = current_right - (cam_right - 1.0)
                 shift = np.array([move_x, 0, 0])
            
            # 动态计算 run_time 以保持速度一致
            # time = dist / speed
            dist = term_obj.width + 0.2
            required_time = dist / base_speed
            
            # 至少给一点时间，避免除零或过快
            if required_time < 0.1: required_time = 0.1
                 
            self.play(
                Write(term_obj),
                self.camera.frame.animate.shift(shift),
                run_time=required_time,
                rate_func=linear
            )
            return term_obj

        ellipsis1 = temp_el1.copy().set_color(SYMBOL_COLOR)
        last_term = add_following_term(ellipsis1, last_term)
        
        generic_term = temp_generic.copy()
        last_term = add_following_term(generic_term, last_term)
        
        ellipsis2 = temp_el2.copy().set_color(SYMBOL_COLOR)
        last_term = add_following_term(ellipsis2, last_term)
        
        # ---------------------------------------------------------
        # 5. 撞墙与破碎 (保持匀速)
        # ---------------------------------------------------------
        
        # 使用之前计算的基础速度
        avg_speed = base_speed
        
        # 阶段1: 镜头移动直到 wall_x 位于屏幕中心
        # 此时镜头中心 x 应该等于 wall_x
        current_cam_x = self.camera.frame.get_x()
        dist_to_wall_center = wall_x - current_cam_x
        
        # 如果距离 > 0，则需要移动
        if dist_to_wall_center > 0:
            time_to_wall = dist_to_wall_center / avg_speed
            self.play(
                self.camera.frame.animate.shift(RIGHT * dist_to_wall_center),
                run_time=time_to_wall,
                rate_func=linear
            )
        
        # 无穷项
        def get_infinite_term_tex():
            content = r"\times \frac{2\infty \times 2\infty}{(2\infty-1)(2\infty+1)}"
            return fr"\textcolor{{red}}{{{content}}}"
            
        infinite_term = MathTex(get_infinite_term_tex(), tex_template=my_template).scale(1.5)
        infinite_term.next_to(ellipsis2, RIGHT, buff=0.2)
        
        # 破碎逻辑
        def shatter_line(line_mob, duration=2.0):
            start = line_mob.get_start()
            end = line_mob.get_end()
            vector = end - start
            fragments = VGroup()
            points = sorted([random.random() for _ in range(9)])
            points = [0] + points + [1]
            for i in range(10):
                p1 = start + vector * points[i]
                p2 = start + vector * points[i+1]
                frag = Line(p1, p2, color=line_mob.get_color(), stroke_width=line_mob.get_stroke_width())
                fragments.add(frag)
            anims = []
            for frag in fragments:
                angle = random.uniform(-PI/3, PI/3)
                # 降低碎片飞行速度以配合慢动作 (原 2-5)
                speed = random.uniform(0.5, 1.5)
                dx = speed * np.cos(angle) * 0.5 
                dy = speed * np.sin(angle) * 0.5
                move_vec = np.array([dx, dy, 0])
                rot_angle = random.uniform(-PI, PI) * 2
                anims.append(
                    frag.animate(run_time=duration, rate_func=linear)
                    .shift(move_vec).rotate(rot_angle).set_opacity(0).scale(0)
                )
            return fragments, anims

        slow_motion_duration = 5.0
        fragments, shatter_anims = shatter_line(rect_right_mid, duration=slow_motion_duration)
        
        self.add(fragments)
        self.remove(rect_right_mid)
        
        # 阶段2: 破碎同时显示 infinite_term，镜头进入慢动作
        # 慢动作系数，0.05 表示速度变为原来的 1/20
        slow_motion_factor = 0.05
        dist_shatter = avg_speed * slow_motion_factor * slow_motion_duration
        
        self.play(
            self.camera.frame.animate.shift(RIGHT * dist_shatter),
            Write(infinite_term),
            *shatter_anims,
            run_time=slow_motion_duration,
            rate_func=linear
        )
        
        # 结果
        # 分拆为等号和数值
        result_eq = MathTex(r"=").scale(1.5).set_color(YELLOW)
        result_pi = MathTex(r"\frac{\pi}{2}").scale(1.5).set_color(YELLOW)
        
        result_eq.next_to(infinite_term, RIGHT, buff=0.5)
        result_pi.next_to(result_eq, RIGHT, buff=0.2)
        
        result_group = VGroup(result_eq, result_pi)
        
        # ---------------------------------------------------------
        # 6. 最终整理与展开
        # ---------------------------------------------------------
        
        # 提前准备展开式，用于计算最终位置
        def get_expanded_wallis_tex():
            eq = colored_tex("=", "symbolcolor")
            parts = [eq]
            times = colored_tex(r"\times", "symbolcolor")
            
            # n=1 to 3
            for n in range(1, 4):
                # 2n / 2n-1
                n_str = colored_tex(str(2*n), "evencolor")
                d1_str = colored_tex(str(2*n-1), "oddcolor")
                parts.append(fr"\frac{{{n_str}}}{{{d1_str}}}")
                parts.append(times)
                
                # 2n / 2n+1
                d2_str = colored_tex(str(2*n+1), "oddcolor")
                parts.append(fr"\frac{{{n_str}}}{{{d2_str}}}")
                parts.append(times)
            
            # n=4 first half: 8/7
            n=4
            n_str = colored_tex(str(2*n), "evencolor")
            d1_str = colored_tex(str(2*n-1), "oddcolor")
            parts.append(fr"\frac{{{n_str}}}{{{d1_str}}}")
            parts.append(times)
            
            parts.append(colored_tex(r"\cdots", "symbolcolor"))
            
            return " ".join(parts)
            
        expanded_formula = MathTex(get_expanded_wallis_tex(), tex_template=my_template).scale(1.5)
        
        # 阶段3: 显示结果，镜头恢复原来的匀速
        # 目标：镜头停止时，屏幕右侧边缘刚好是 expanded_formula 的右边缘
        # 布局逻辑: [result_pi] [buff] [expanded_formula] |<-- Screen Edge
        
        buff = 0.5
        # 计算宽度时只考虑 pi/2 和 展开式 (因为等号会被消掉)
        total_content_width = result_pi.width + buff + expanded_formula.width
        
        # final_cam_x 计算
        final_cam_x = result_pi.get_left()[0] + total_content_width - frame_width / 2
        
        current_cam_x = self.camera.frame.get_x()
        dist_needed = final_cam_x - current_cam_x
        
        # 计算时间 (保持匀速)
        if dist_needed < 0: dist_needed = 0 
        
        actual_time = dist_needed / avg_speed
        if actual_time < 0.1: actual_time = 0.1

        self.play(
            self.camera.frame.animate.shift(RIGHT * dist_needed),
            Write(result_group),
            run_time=actual_time,
            rate_func=linear
        )
        
        # 此时镜头停止在最终位置
        
        # 2. 收集需要清理的对象
        objects_to_fade = VGroup(
            infinite_term, 
            fragments,
            ellipsis2,
            generic_term,
            ellipsis1,
            terms,
            rect_left, rect_top, rect_bottom, rect_right_top, rect_right_bot,
            rect_fill,
            result_eq # 加上等号
        )
        
        # 淡出左侧杂物，result_pi 保持不动
        self.play(
            FadeOut(objects_to_fade),
            run_time=1.5
        )
        
        # 3. 显示展开式
        expanded_formula.next_to(result_pi, RIGHT, buff=buff)
        
        self.play(Write(expanded_formula), run_time=3.0)
        self.wait(3)
