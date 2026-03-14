from manim import *
import numpy as np

class ExtendedFractionAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#16161d"
        # 1. 创建对象
        # -----------------------------------------
        
        # 分子：为了方便控制，我们将字符串拆得更细一些，虽然MathTex会自动拆分，
        # 但显式从对象中切片更准确。
        # 这里的 substring 逻辑：MathTex 会把运算符和字符分开作为子对象
        numerator = MathTex(r"0 + 1 + 2 + 3 + \cdots + ", r"n")
        
        # 设置颜色：前半部分默认白色，最后一部分(n)设为蓝色
        numerator[0].set_color(WHITE)
        numerator[1].set_color(BLUE)
        
        # 分母：n + n + ... + n
        denominator = MathTex(r"n + n + n + n + \cdots + n")
        
        # 分离分母中的元素
        # 在 "n + n + n + n + ... + n" 中：
        # 偶数索引 (0, 2, 4...) 是 'n'
        # 奇数索引 (1, 3, 5...) 是 '+' 或 '\cdots'
        denom_ns = VGroup(*[denominator[i] for i in range(0, len(denominator), 2)])
        denom_others = VGroup(*[denominator[i] for i in range(1, len(denominator), 2)])
        
        # 设置分母中 n 的颜色为蓝色
        denom_ns.set_color(BLUE)
        denom_others.set_color(WHITE)
        
        # 分数线
        fraction_line = Line(LEFT, RIGHT) # 长度稍后自动适配
        
        # 等号和答案
        equals_sign = MathTex("=")
        answer = MathTex(r"\frac{1}{2}", color=YELLOW)
        
        # 2. 布局排版 (在动画开始前先排好位置)
        # -----------------------------------------
        
        # 临时组合以便计算位置
        # 先把分子放在上面
        numerator.move_to(UP * 0.8)
        
        # 确定分数线长度 (比分子稍宽)
        fraction_line.match_width(numerator)
        fraction_line.scale(1.1) # 稍微拉长一点点
        fraction_line.next_to(numerator, DOWN, buff=0.2)
        
        # 分母放在分数线下面
        denominator.next_to(fraction_line, DOWN, buff=0.2)
        
        # 等号和答案放在右边
        equals_sign.next_to(fraction_line, RIGHT, buff=0.4)
        answer.next_to(equals_sign, RIGHT, buff=0.2)
        
        # 将整体居中
        full_group = VGroup(numerator, fraction_line, denominator, equals_sign, answer)
        full_group.move_to(ORIGIN)
        fraction_group = VGroup(numerator, fraction_line, denominator)
        rect = SurroundingRectangle(
            fraction_group,
            color=WHITE,
            stroke_width=2,
            fill_opacity=0,
            buff=0.02
        )
        
        # 3. 执行动画 sequence
        # -----------------------------------------
        
        # 第一步：渲染白色分子部分 (0+1+2+3+...+)
        self.play(Write(numerator[0]), run_time=1.5)
        self.wait(0.5)
        
        # 第二步：渲染蓝色 n
        self.play(Write(numerator[1]), run_time=0.5)
        self.wait(0.5)
        
        # 第三步：蓝色 n 分身到分母位置
        # 我们使用 TransformFromCopy，从分子的 n 变换出分母的每一个 n
        animations = [
            TransformFromCopy(numerator[1], target_n) 
            for target_n in denom_ns
        ]
        
        self.play(*animations, Create(rect), run_time=2, lag_ratio=0.1)
        self.wait(0.5)
        
        # 第四步：添加分母的加号 (白色)
        self.play(Write(denom_others), run_time=1)
        self.wait(0.5)
        
        # 第五步：渲染分数线、等号、以及黄色的 1/2
        self.play(
            Create(fraction_line),
            Write(equals_sign),
            Write(answer),
            run_time=1.5
        )
        
        self.wait(3)

        num_bars = 8
        bar_width = 0.5
        unit_h = 0.5
        baseline_y = -2
        start_x = -(num_bars * bar_width) / 2 + bar_width / 2
        bars = []
        targets = []
        for i in range(num_bars):
            x = start_x + i * bar_width
            h_target = max(i * unit_h, 0.001)
            r0 = Rectangle(width=bar_width, height=0.001, color=WHITE, stroke_width=2, fill_opacity=0)
            r0.move_to(np.array([x, 0, 0]))
            r0.align_to(np.array([0, baseline_y, 0]), DOWN)
            r1 = Rectangle(width=bar_width, height=h_target, color=WHITE, stroke_width=2, fill_opacity=0)
            r1.move_to(np.array([x, 0, 0]))
            r1.align_to(np.array([0, baseline_y, 0]), DOWN)
            bars.append(r0)
            targets.append(r1)
        self.add(*bars)
        anims = [Transform(bars[i], targets[i], run_time=1.2) for i in range(num_bars)]
        self.play(
            LaggedStart(*anims, lag_ratio=0.1),
            numerator.animate.move_to(UP * 2.5),
            FadeOut(rect),
            FadeOut(equals_sign),
            FadeOut(answer),
            FadeOut(fraction_line),
            FadeOut(denominator),
            run_time=2.5
        )
        self.wait(0.5)
        targets_sq = []
        for i in range(num_bars):
            h_cur = max(bars[i].get_height(), 0.001)
            h_sq = max(h_cur * h_cur, 0.001)
            x = bars[i].get_center()[0]
            r2 = Rectangle(width=bar_width, height=h_sq, color=WHITE, stroke_width=2, fill_opacity=0)
            r2.move_to(np.array([x, 0, 0]))
            r2.align_to(np.array([0, baseline_y, 0]), DOWN)
            targets_sq.append(r2)
        exps = []
        for i in [0, 2, 4, 6]:
            e = MathTex("2", color=WHITE).scale(0.55)
            e.move_to(numerator[0][i].get_corner(UR) + RIGHT * 0.1 + UP * 0.15)
            exps.append(e)
        e_n = MathTex("2", color=WHITE).scale(0.55)
        e_n.move_to(numerator[1].get_corner(UR) + RIGHT * 0.1 + UP * 0.15)
        exps.append(e_n)
        transforms_sq = [Transform(bars[i], targets_sq[i]) for i in range(num_bars)]
        self.play(
            *transforms_sq,
            *[Write(e) for e in exps],
            run_time=1.5
        )
        self.wait(0.5)
        available_height = 3.2
        base_heights = [max(i * unit_h, 0.001) for i in range(num_bars)]
        for k in [3, 4, 5]:
            heights = [max(h ** k, 0.001) for h in base_heights]
            scale_y = min(1.0, available_height / max(heights)) if max(heights) > 0 else 1.0
            targets_k = []
            for i in range(num_bars):
                x = bars[i].get_center()[0]
                h_scaled = heights[i] * scale_y
                rk = Rectangle(width=bar_width, height=h_scaled, color=WHITE, stroke_width=2, fill_opacity=0)
                rk.move_to(np.array([x, 0, 0]))
                rk.align_to(np.array([0, baseline_y, 0]), DOWN)
                targets_k.append(rk)
            exp_new = []
            for e in exps:
                en = MathTex(str(k), color=WHITE).scale(0.55)
                en.move_to(e.get_center())
                exp_new.append(en)
            self.play(
                *[Transform(bars[i], targets_k[i]) for i in range(num_bars)],
                *[Transform(exps[j], exp_new[j]) for j in range(len(exps))],
                run_time=1.5
            )
            self.wait(0.5)
        bars_group = VGroup(*bars)
        self.play(
            FadeOut(bars_group),
            numerator.animate.shift(UP * 0.6),
            *[e.animate.shift(UP * 0.6) for e in exps],
            run_time=1.0
        )
        exp2_new = []
        for e in exps:
            en = MathTex("2", color=WHITE).scale(0.55)
            en.move_to(e.get_center())
            exp2_new.append(en)
        self.play(*[Transform(exps[i], exp2_new[i]) for i in range(len(exps))], run_time=0.8)
        # ================= 终极：对齐排版 + 大小一致 + 全从分子 n^2 发射（不读 tex_string） =================

        fraction_line2 = Line(LEFT, RIGHT)
        fraction_line2.match_width(numerator)
        fraction_line2.scale(1.1)
        fraction_line2.next_to(numerator, DOWN, buff=0.2)

        # 统一分母基准 y（完全按你参考）
        dummy_denom = MathTex("n").next_to(fraction_line2, DOWN, buff=0.3)
        denom_y = dummy_denom.get_y()

        # ---------- 1) 发射器：n^2 + \cdots 全放在分子的 n^2 位置 ----------
        emitter_n = numerator[1].copy()        # 蓝 n（与分子一致）
        emitter_2 = exp2_new[-1].copy()        # 上标2（与你之前一致）

        # 分子里的一个 + 和一个 \cdots，直接按索引取（不需要 tex_string）
        emitter_plus = numerator[0][1].copy()  # 第一个 + 一定在这里（与你判断 i in [0,2,4,6] 一致）
        emitter_dots = numerator[0][-2].copy() # 通常倒数第二个是 \cdots（最后一个是 +）

        # 把上标2摆到 n 的右上角，形成 n^2
        emitter_2.move_to(emitter_n.get_corner(UR) + RIGHT * 0.10 + UP * 0.15)

        # 把 + 和 \cdots 摆在 n^2 右侧一点点（看起来同一发射点喷出）
        emitter_plus.move_to(emitter_n.get_center() + RIGHT * 0.55)
        emitter_dots.move_to(emitter_n.get_center() + RIGHT * 1.10)

        emitter = VGroup(emitter_n, emitter_2, emitter_plus, emitter_dots)
        emitter.move_to(numerator[1].get_center())  # 发射点锚在分子 n 的位置
        emitter.set_opacity(0)  # 想看到淡淡发射点就改成 0.15
        self.add(emitter)

        term_groups = []

        # 如果你想从右到左，就用 reversed(range(...))
        for i in reversed(range(len(numerator[0]))):
            if i in [0, 2, 4, 6]:
                # --- 这一项：n 和 2 同时飞到目标 n^2 ---
                target_n = numerator[1].copy()
                target_n.set_x(numerator[0][i].get_x())
                target_n.set_y(denom_y)

                target_2 = exp2_new[-1].copy()
                target_2.move_to(target_n.get_corner(UR) + RIGHT * 0.10 + UP * 0.15)

                a_n = TransformFromCopy(emitter_n, target_n)
                a_2 = TransformFromCopy(emitter_2, target_2)

                # 先把这一项组加进去（符号稍后在对应分支里补）
                term_groups.append(AnimationGroup(a_n, a_2, lag_ratio=0.0))

            else:
                # --- 符号：把它并入“上一项组”，这样每个 n^2 飞完立刻带出它后面的符号 ---
                target_sign = numerator[0][i].copy()
                target_sign.set_y(denom_y)

                if i == len(numerator[0]) - 2:
                    a_s = TransformFromCopy(emitter_dots, target_sign)
                else:
                    a_s = TransformFromCopy(emitter_plus, target_sign)

                # 把符号动画合并到上一个 term_group 里
                # 注意：这依赖你的表达式结构是 (n^2 符号 n^2 符号 ...)，符号总跟在上一项后
                if len(term_groups) > 0:
                    # 取出上一组，扩展为 (原来的 n,2 同时飞) + (符号同时飞)
                    prev = term_groups.pop()
                    # prev.animations 是内部列表，不同版本可能叫 .animations 或 .anims
                    # 这里用最稳的方式：重新组一个 AnimationGroup
                    # 注意：prev 可能本身是 AnimationGroup，直接把 prev 和 a_s 再包一次即可
                    term_groups.append(AnimationGroup(prev, a_s, lag_ratio=0.0))
                else:
                    # 兜底：如果没有上一项（理论上不会发生），就单独成组
                    term_groups.append(AnimationGroup(a_s, lag_ratio=0.0))

        # 最后一项（分子蓝 n）也落成 n^2：作为最后一组
        target_n_final = numerator[1].copy()
        target_n_final.set_x(numerator[1].get_x())
        target_n_final.set_y(denom_y)

        target_2_final = exp2_new[-1].copy()
        target_2_final.move_to(target_n_final.get_corner(UR) + RIGHT * 0.10 + UP * 0.15)

        term_groups.append(
            AnimationGroup(
                TransformFromCopy(emitter_n, target_n_final),
                TransformFromCopy(emitter_2, target_2_final),
                lag_ratio=0.0
            )
        )

        # 播放：分数线先出来，同时开始第一项；其余项依次启动（明显“逐个填满”）
        self.play(
            Create(fraction_line2),
            LaggedStart(*term_groups, lag_ratio=0.1),
            run_time=2.0
        )
        self.wait(2)



        # ================= 新增部分：n=1, n=2, n=3 的具体算式展示 =================
        
        # 1. 调整现有公式位置（不清除，而是上移并缩小）
        # 获取当前屏幕上的所有对象（即顶部的通项公式）
        top_formula_group = Group(*self.mobjects)
        
        # 将顶部公式向上移动并稍微缩小，留出下方空间
        self.play(
            top_formula_group.animate.scale(0.8).to_edge(UP, buff=0.5),
            run_time=1.5
        )
        
        # 2. 定义 n=1, n=2, n=3 的内容
        # 字体稍微缩小一些 scale(0.8)
        
        # n=1
        t1_label = MathTex("n=1").scale(0.8)
        t1_eq = MathTex(r"\frac{0^2+1^2}{1^2+1^2} = \frac{1}{2} = 0.5").scale(0.8)
        
        # n=2
        t2_label = MathTex("n=2").scale(0.8)
        t2_eq = MathTex(r"\frac{0+1+4}{4+4+4} = \frac{5}{12} = 0.41\dot{6}").scale(0.8)
        
        # n=3
        t3_label = MathTex("n=3").scale(0.8)
        t3_eq = MathTex(r"\frac{0+1+4+9}{9+9+9+9} = \frac{14}{36} = 0.3\dot{8}").scale(0.8)
        
        # 3. 布局
        # 基准位置：第一行在顶部公式下方一定距离
        # 比如从 UP*1.0 开始，每行间隔 1.5
        
        start_y = 1.0
        line_spacing = 1.5
        left_align_x = -4.0  # 稍微靠左
        
        # 第一行位置
        t1_label.move_to(np.array([left_align_x, start_y, 0]))
        t1_eq.next_to(t1_label, RIGHT, buff=0.5)
        
        # 第二行位置
        t2_label.move_to(np.array([left_align_x, start_y - line_spacing, 0]))
        t2_eq.next_to(t2_label, RIGHT, buff=0.5)
        
        # 第三行位置
        t3_label.move_to(np.array([left_align_x, start_y - line_spacing * 2, 0]))
        t3_eq.next_to(t3_label, RIGHT, buff=0.5)
        
        # 4. 动画执行
        # 同时显示 n=1, n=2, n=3
        self.play(
            Write(t1_label),
            Write(t2_label),
            Write(t3_label),
            run_time=1.0
        )
        self.wait(0.5)
        
        # 依次显示算式
        self.play(Write(t1_eq), run_time=1.0)
        self.wait(0.5)
        
        self.play(Write(t2_eq), run_time=1.0)
        self.wait(0.5)
        
        self.play(Write(t3_eq), run_time=1.0)
        self.wait(2)

         # ================= 新增部分：滚动列表效果 =================

         # 1. 准备数据
         # 将现有的 n=1,2,3 打包成 Group 以便操作
        row1 = VGroup(t1_label, t1_eq)
        row2 = VGroup(t2_label, t2_eq)
        row3 = VGroup(t3_label, t3_eq)

         # 定义后续的 n=4, 5, 6
         # n=4: 0+1+4+9+16 / 16+16+16+16+16 = 30 / 80 = 0.375
        t4_label = MathTex("n=4").scale(0.8)
        t4_eq = MathTex(r"\frac{0+1+4+9+16}{16+16+16+16+16} = \frac{30}{80} = 0.375").scale(0.8)
        row4 = VGroup(t4_label, t4_eq)

         # n=5: 0+1+4+9+16+25 / 25*6(150) = 55/150 = 0.366...
        t5_label = MathTex("n=5").scale(0.8)
        t5_eq = MathTex(r"\frac{0+1+4+9+16+25}{25+25+25+25+25+25} = \frac{55}{150} = 0.3\dot{6}").scale(0.8)
        row5 = VGroup(t5_label, t5_eq)

         # n=6: 0+1+4+9+16+25+36 / 36*7(252) = 91/252 = 0.36111...
        t6_label = MathTex("n=6").scale(0.8)
         # 分母太长可能超出屏幕，稍微缩小一点
        t6_eq = MathTex(r"\frac{0+1+4+9+16+25+36}{36+36+36+36+36+36+36} = \frac{91}{252} = 0.36\dot{1}").scale(0.7)
        row6 = VGroup(t6_label, t6_eq)

         # 预先设置后续行的布局位置（在屏幕下方看不见的位置）
         # 参考之前的布局逻辑：
         # line_spacing = 1.5
         # start_y = 1.0
         # row1_y = 1.0
         # row2_y = -0.5
         # row3_y = -2.0
         # 那么 row4 初始应该在 -3.5，row5 在 -5.0 ...

        rows_queue = [row4, row5, row6]
        current_rows = [row1, row2, row3]

         # 辅助函数：将一行移动到指定位置
         # 这里我们每次只处理“进入视野”的那一行，其他行通过相对移动实现
         
         # 循环执行滚动动画
        for next_row in rows_queue:
             # 1. 计算布局
             # 新行先放在屏幕下方 (当前最后一行下方 line_spacing 处)
             # 其实就是 start_y - 3 * line_spacing 的位置
             # 但为了通用，我们直接根据 current_rows[-1] 的位置来定
             
             # 注意：next_row 此时还是散的，我们需要先给它排好相对位置
             # label 在左，eq 在右
            next_row[0].move_to(np.array([left_align_x, start_y - 3 * line_spacing, 0]))
            next_row[1].next_to(next_row[0], RIGHT, buff=0.5)
             
             # 设置初始透明度为 0 (从下方淡入)
            next_row.set_opacity(0)
            self.add(next_row) # 添加到场景中，但看不见

             # 2. 动画：整体上移
             # 顶部的行：向上移动并淡出 (模拟越接近边缘透明度越高)
            top_row = current_rows.pop(0)
             
             # 剩下的行：向上移动
            move_anims = [row.animate.shift(UP * line_spacing) for row in current_rows]
             
             # 新行：向上移动并淡入
             # 注意：next_row 已经在正确位置的下方了，shift UP 后刚好到最下面一行的位置
             # 使用 AnimationGroup 来组合，确保动画同时进行
            enter_anim = next_row.animate.shift(UP * line_spacing).set_opacity(1)
             
             # 顶行：向上移动并变透明
             # 我们可以让它移动稍微多一点或者刚好移出视野
            exit_anim = top_row.animate.shift(UP * line_spacing).set_opacity(0)
             
             # 执行动画
            self.play(
                 exit_anim,
                 *move_anims,
                 enter_anim,
                 run_time=1.5
             )
             
             # 动画结束后移除不可见的顶行
            self.remove(top_row)
             
             # 更新当前行列表
            current_rows.append(next_row)
             
            # 停顿 1 秒
            self.wait(1.0)
         
         # ================= 新增部分：n=7 到 n=10 连续滑动 =================
         
         # 定义 n=7, 8, 9, 10
         # 使用省略号以节省空间
         
         # n=7: 140 / 392 = 0.35714...
        t7_label = MathTex("n=7").scale(0.8)
        t7_eq = MathTex(r"\frac{0+1+\cdots+49}{49+49+\cdots+49} = \frac{140}{392} \approx 0.357").scale(0.8)
        row7 = VGroup(t7_label, t7_eq)
         
         # n=8: 204 / 576 = 0.35416...
        t8_label = MathTex("n=8").scale(0.8)
        t8_eq = MathTex(r"\frac{0+1+\cdots+64}{64+64+\cdots+64} = \frac{204}{576} \approx 0.354").scale(0.8)
        row8 = VGroup(t8_label, t8_eq)
         
         # n=9: 285 / 810 = 0.35185...
        t9_label = MathTex("n=9").scale(0.8)
        t9_eq = MathTex(r"\frac{0+1+\cdots+81}{81+81+\cdots+81} = \frac{285}{810} \approx 0.352").scale(0.8)
        row9 = VGroup(t9_label, t9_eq)
         
         # n=10: 385 / 1100 = 0.35
        t10_label = MathTex("n=10").scale(0.8)
        t10_eq = MathTex(r"\frac{0+1+\cdots+100}{100+100+\cdots+100} = \frac{385}{1100} = 0.35").scale(0.8)
        row10 = VGroup(t10_label, t10_eq)
         
        rows_queue_continuous = [row7, row8, row9, row10]
         
         # 循环执行连续滚动动画 (无停顿)
        for next_row in rows_queue_continuous:
             # 1. 计算布局
             next_row[0].move_to(np.array([left_align_x, start_y - 3 * line_spacing, 0]))
             next_row[1].next_to(next_row[0], RIGHT, buff=0.5)
             
             next_row.set_opacity(0)
             self.add(next_row)

             # 2. 动画：整体上移
             top_row = current_rows.pop(0)
             
             move_anims = [row.animate.shift(UP * line_spacing) for row in current_rows]
             
             enter_anim = next_row.animate.shift(UP * line_spacing).set_opacity(1)
             
             exit_anim = top_row.animate.shift(UP * line_spacing).set_opacity(0)
             
             # 执行动画，稍微加快一点节奏
             self.play(
                 exit_anim,
                 *move_anims,
                 enter_anim,
                 run_time=1.2, # 稍微加快
                 rate_func=linear # 线性速度，看起来更像连续滑动
             )
             
             self.remove(top_row)
             current_rows.append(next_row)
             
             # 这里不再 wait(1.0)，实现连续效果
         
        self.wait(2)

        # ================= 新增部分：快速回滚到 n=1 =================
        
        # 定义回滚队列 (从当前屏幕上方的 row7 一直到 row1)
        rows_reverse_queue = [row7, row6, row5, row4, row3, row2, row1]
        
        for prev_row in rows_reverse_queue:
            # 1. 准备新行 (从上方进入)
            # 位置：start_y + line_spacing (即上方看不见的位置)
            # current_rows[0] 目前在 start_y
            # 所以 prev_row 放在 start_y + line_spacing
            
            # 由于 VGroup 内部元素的相对位置可能乱了，最好重置一下
            # 但这里我们一直用 move_to 和 next_to 应该没问题
            prev_row[0].move_to(np.array([left_align_x, start_y + line_spacing, 0]))
            prev_row[1].next_to(prev_row[0], RIGHT, buff=0.5)
            
            prev_row.set_opacity(0)
            self.add(prev_row)
            
            # 2. 准备移除的行 (底部行)
            bottom_row = current_rows.pop() # 取出最后一个
            
            # 3. 动画
            # 所有行向下移动
            # prev_row (在新顶) -> shift(DOWN) -> opacity 1
            # current_rows (中间两行) -> shift(DOWN)
            # bottom_row (旧底) -> shift(DOWN) -> opacity 0
            
            move_anims = [row.animate.shift(DOWN * line_spacing) for row in current_rows]
            
            enter_anim = prev_row.animate.shift(DOWN * line_spacing).set_opacity(1)
            
            exit_anim = bottom_row.animate.shift(DOWN * line_spacing).set_opacity(0)
            
            self.play(
                enter_anim,
                *move_anims,
                exit_anim,
                run_time=0.3, # 快速回滚
                rate_func=linear
            )
            
            self.remove(bottom_row)
            current_rows.insert(0, prev_row)
            
        self.wait(2)
        # ================= 新增部分：替换小数为分数形式 + 滚动到 n=10 =================

        # 1. 替换 n=1, n=2, n=3
        # n=1
        t1_eq_new = MathTex(r"\frac{0^2+1^2}{1^2+1^2} = \frac{1}{2} =", r"\frac{1}{3}", "+", r"\frac{1}{6}").scale(0.8)
        t1_eq_new[1].set_color(YELLOW)
        t1_eq_new[2].set_color(WHITE)
        t1_eq_new[3].set_color(WHITE)
        t1_eq_new.next_to(t1_label, RIGHT, buff=0.5)

        # n=2
        t2_eq_new = MathTex(r"\frac{0+1+4}{4+4+4} = \frac{5}{12} =", r"\frac{1}{3}", "+", r"\frac{1}{12}").scale(0.8)
        t2_eq_new[1].set_color(YELLOW)
        t2_eq_new[2].set_color(WHITE)
        t2_eq_new[3].set_color(WHITE)
        t2_eq_new.next_to(t2_label, RIGHT, buff=0.5)

        # n=3
        t3_eq_new = MathTex(r"\frac{0+1+4+9}{9+9+9+9} = \frac{14}{36} =", r"\frac{1}{3}", "+", r"\frac{1}{18}").scale(0.8)
        t3_eq_new[1].set_color(YELLOW)
        t3_eq_new[2].set_color(WHITE)
        t3_eq_new[3].set_color(WHITE)
        t3_eq_new.next_to(t3_label, RIGHT, buff=0.5)

        self.play(
            Transform(t1_eq, t1_eq_new),
            Transform(t2_eq, t2_eq_new),
            Transform(t3_eq, t3_eq_new),
            run_time=1.5
        )
        self.wait(1)

        # 2. 准备 n=4 到 n=10 的新行 (按规律 1/3 + 1/6n)
        
        def create_row_complex(n, left_latex, denom_val):
             label = MathTex(f"n={n}").scale(0.8)
             eq = MathTex(left_latex, r"\frac{1}{3}", "+", r"\frac{1}{" + str(denom_val) + "}").scale(0.8)
             eq[1].set_color(YELLOW)
             eq[2].set_color(WHITE)
             eq[3].set_color(WHITE)
             return VGroup(label, eq)
             
        # n=4
        row4_new = create_row_complex(4, r"\frac{30}{80} =", 24)
        # n=5
        row5_new = create_row_complex(5, r"\frac{55}{150} =", 30)
        # n=6
        row6_new = create_row_complex(6, r"\frac{91}{252} =", 36)
        # n=7
        row7_new = create_row_complex(7, r"\frac{140}{392} =", 42)
        # n=8
        row8_new = create_row_complex(8, r"\frac{204}{576} =", 48)
        # n=9
        row9_new = create_row_complex(9, r"\frac{285}{810} =", 54)
        # n=10
        row10_new = create_row_complex(10, r"\frac{385}{1100} =", 60)
        
        rows_new_queue = [row4_new, row5_new, row6_new, row7_new, row8_new, row9_new, row10_new]

        # 3. 滚动动画
        
        # ================= 图形参数配置 =================
        # 您可以在这里调整位置和大小
        GRAPH_CENTER = np.array([2.5, 0, 0])  # 整体中心位置 
        BLUE_BOX_WIDTH = 3.0                  # 内部蓝框宽度 (原为 3.0)
        BLUE_BOX_HEIGHT = 3.0                 # 内部蓝框高度 (原为 3.0)
        # ===============================================

        # Helper for Riemann Sum Graph
        def create_graph_content(n):
            # Blue box dimensions (fixed)
            box_w, box_h = BLUE_BOX_WIDTH, BLUE_BOX_HEIGHT
            # Bottom-Left of Blue Box relative to GRAPH_CENTER
            origin = GRAPH_CENTER + np.array([-box_w/2, -box_h/2, 0])
            
            rects = VGroup()
            # We want n rectangles for k=0 to n
            # User said "n=5 ... 6 rectangles". This means k=0,1,2,3,4,5.
            # Rect width
            dx = box_w / n
            
            for k in range(n + 1):
                # Height formula: h = box_h * (k/n)^2
                h = box_h * (k / n) ** 2
                
                # Rectangle
                rect = Rectangle(width=dx, height=h if h > 1e-6 else 1e-6)
                rect.set_stroke(WHITE, 2)
                rect.set_fill(opacity=0)
                
                # Position
                # Center x = origin_x + k*dx + dx/2
                # Center y = origin_y + h/2
                rect.move_to(origin + np.array([k*dx + dx/2, h/2, 0]))
                
                rects.add(rect)
            
            return rects

        current_graph_mobject = None
        
        for next_row in rows_new_queue:
            # Layout logic (same as before)
            next_row[0].move_to(np.array([left_align_x, start_y - 3 * line_spacing, 0]))
            next_row[1].next_to(next_row[0], RIGHT, buff=0.5)
            next_row.set_opacity(0)
            self.add(next_row)
            
            top_row = current_rows.pop(0)
            move_anims = [row.animate.shift(UP * line_spacing) for row in current_rows]
            enter_anim = next_row.animate.shift(UP * line_spacing).set_opacity(1)
            exit_anim = top_row.animate.shift(UP * line_spacing).set_opacity(0)
            
            animations = [exit_anim, *move_anims, enter_anim]
            
            # Special check for n=6 (row6_new entering)
            if next_row == row6_new:
                # 1. Formula Animation (Limit)
                limit_eq = MathTex(r"= \frac{1}{3} + \frac{1}{6n}")
                limit_eq[0][1:4].set_color(YELLOW) # 1/3
                limit_eq[0][4].set_color(WHITE) # +
                limit_eq[0][5:].set_color(WHITE) # 1/6n
                
                shift_vec = LEFT * 1.0
                animations.append(top_formula_group.animate.shift(shift_vec))
                
                dummy_top = top_formula_group.copy().shift(shift_vec)
                limit_eq.next_to(dummy_top, RIGHT, buff=0.2)
                animations.append(Write(limit_eq))
                
                # 2. Graph Animation (Enter)
                # Blue Box
                blue_box = Rectangle(width=BLUE_BOX_WIDTH, height=BLUE_BOX_HEIGHT).move_to(GRAPH_CENTER)
                blue_box.set_stroke(BLUE, 2)
                blue_box.set_fill(opacity=0)
                
                # Graph for n=5
                graph_n5 = create_graph_content(5)
                
                right_side_group = VGroup(blue_box, graph_n5)
                animations.append(FadeIn(right_side_group))
                
                current_graph_mobject = graph_n5
            
            # Logic for subsequent rows (n=7, 8, 9, 10)
            elif current_graph_mobject is not None:
                # Determine target n
                target_n = 0
                if next_row == row7_new: target_n = 6
                elif next_row == row8_new: target_n = 7
                elif next_row == row9_new: target_n = 8
                elif next_row == row10_new: target_n = 9
                
                if target_n > 0:
                    new_graph = create_graph_content(target_n)
                    # We only transform the graph content (rects + label), container/blue box stay
                    animations.append(Transform(current_graph_mobject, new_graph))
            
            self.play(*animations, run_time=1.5, rate_func=linear)
            
            self.remove(top_row)
            current_rows.append(next_row)
            
        # ================= 新增部分：加速滑动至 n->infinity =================
        
        # 定义后续的 n 序列
        acceleration_sequence = list(range(11, 21)) + [30, 50, 100]
        
        # 初始速度
        current_run_time = 0.8
        min_run_time = 0.05
        
        for i, n_val in enumerate(acceleration_sequence):
            # 1. 准备新行 (只显示 n=...)
            label_text = f"n={n_val}"
            row_label = MathTex(label_text).scale(0.8)
            row_eq = MathTex(r"\cdots").scale(0.8)
            
            next_row = VGroup(row_label, row_eq)
            
            # Layout
            next_row[0].move_to(np.array([left_align_x, start_y - 3 * line_spacing, 0]))
            next_row[1].next_to(next_row[0], RIGHT, buff=0.5)
            
            next_row.set_opacity(0)
            self.add(next_row)
            
            # 2. 动画参数：加速
            if i < 10:
                current_run_time = max(min_run_time, current_run_time * 0.8)
            else:
                current_run_time = min_run_time # 保持最高速
            
            # 3. 构建动画
            top_row = current_rows.pop(0)
            move_anims = [row.animate.shift(UP * line_spacing) for row in current_rows]
            enter_anim = next_row.animate.shift(UP * line_spacing).set_opacity(1)
            exit_anim = top_row.animate.shift(UP * line_spacing).set_opacity(0)
            
            animations = [exit_anim, *move_anims, enter_anim]
            
            # 4. 右侧图形更新
            # n=10 对应 9 个矩形 (0 to 9) -> range(10) -> 10 rects?
            # 之前代码: create_graph_content(n) 生成 range(n+1) -> n+1 个矩形
            # n=5 -> 0,1,2,3,4,5 -> 6 rects.
            # n=10 -> row10 -> target_n=9 -> 0..9 -> 10 rects.
            # 所以这里 n_val 对应 target_n = n_val - 1
            
            graph_n = n_val - 1
            new_graph = create_graph_content(graph_n)
            animations.append(Transform(current_graph_mobject, new_graph))
            
            self.play(*animations, run_time=current_run_time, rate_func=linear)
            
            self.remove(top_row)
            current_rows.append(next_row)
        
        # ================= 最后一步：n -> infinity =================
        
        # 1. 准备 infinity 行
        inf_label = MathTex(r"n \to \infty").scale(0.8)
        inf_eq = MathTex(r"").scale(0.8) # Empty
        inf_row = VGroup(inf_label, inf_eq)
        
        inf_row[0].move_to(np.array([left_align_x, start_y - 3 * line_spacing, 0]))
        inf_row.set_opacity(0)
        self.add(inf_row)
        
        # 2. 准备最终的光滑曲线图形 y=x^2
        def get_smooth_curve_group():
            box_w, box_h = BLUE_BOX_WIDTH, BLUE_BOX_HEIGHT
            origin = GRAPH_CENTER + np.array([-box_w/2, -box_h/2, 0])
            
            # 绘制曲线 (描边)
            curve_points = [origin + np.array([t * box_w, (t**2) * box_h, 0]) for t in np.linspace(0, 1, 100)]
            curve_path = VMobject()
            curve_path.set_points_smoothly(curve_points)
            curve_path.set_stroke(WHITE, 2)
            
            # 填充面积
            poly_points = [origin, origin + np.array([box_w, 0, 0])]
            poly_points.extend(reversed(curve_points))
            
            area = Polygon(*poly_points)
            area.set_stroke(width=0)
            area.set_fill(WHITE, opacity=0.2)
            
            # 标签 x^2
            label_pos = origin + np.array([0.5 * box_w, 0.25 * box_h, 0]) + np.array([0, 0.5, 0])
            label = MathTex("x^2").scale(0.8)
            label.move_to(label_pos)
            
            return VGroup(area, curve_path, label)

        final_curve_group = get_smooth_curve_group()
        
        # 3. 动画：最后一次滚动
        top_row = current_rows.pop(0)
        move_anims = [row.animate.shift(UP * line_spacing) for row in current_rows]
        enter_anim = inf_row.animate.shift(UP * line_spacing).set_opacity(1)
        exit_anim = top_row.animate.shift(UP * line_spacing).set_opacity(0)
        
        animations = [exit_anim, *move_anims, enter_anim]
        # 将当前图形（矩形）变换为最终的曲线组（面积 + 曲线 + 标签）
        animations.append(Transform(current_graph_mobject, final_curve_group))
        
        self.play(*animations, run_time=1.5)
        
        self.remove(top_row)
        current_rows.append(inf_row)
        
        # 4. 清理左侧，只保留 n=infinity
        # 淡出除了最后一行(infinity)之外的所有行
        rows_to_remove = current_rows[:-1]
        self.play(
            *[FadeOut(row) for row in rows_to_remove],
            run_time=1.0
        )
        current_rows = [current_rows[-1]]
        
        # 将 n->infinity 移动到更醒目的位置 (屏幕纵轴的一半，即 y=0)
        self.play(
            inf_row.animate.move_to(np.array([left_align_x, 0, 0])),
            run_time=1.0
        )
        
        self.wait(1)

        # ================= 新增：推广 n -> infinity, p -> m =================
        
        # 1. 移动和重组
        # ----------------------
        
        # 将图形移动到中心 (x=0)
        # 将公式向右移动 (x=0)
        # 它们将在水平方向上大致居中
        
        # 用户要求：将图形向右移动
        # 原 GRAPH_CENTER = [2.5, 0, 0]
        # 我们将其移动到更靠右的位置，例如 [5.0, 0, 0]
        target_graph_pos = np.array([5.0, 0, 0]) 
        shift_graph = target_graph_pos - GRAPH_CENTER
        
        shift_formula = RIGHT * 1.0 # 公式向右移动
        
        graph_group = VGroup(blue_box, current_graph_mobject)
        
        self.play(
            FadeOut(limit_eq),
            top_formula_group.animate.shift(shift_formula),
            graph_group.animate.shift(shift_graph),
            # 同时也移动 inf_row 以便给表格腾位置（或者表格直接生成在 inf_row 位置）
            # inf_row 之前在 [left_align_x, 0, 0]
            # 我们先淡出 inf_row，因为表格里包含类似信息
            FadeOut(inf_row),
            run_time=1.5
        )
        
        # 2. 设置表格
        # ---------------------------------------------
        
        # 表格位置：在屏幕左侧，大致在原 inf_row 的位置
        table_center = np.array([-1.5, 0, 0])
        
        # 构建表格内容
        # Row 1: 指数 m, 1, 2, 3, 4, m
        h_scale = 0.7
        
        t_idx = VGroup(Text("指数：", font_size=24), MathTex("m")).arrange(RIGHT, buff=0.1)
        t_1 = MathTex("1")
        t_2 = MathTex("2")
        t_3 = MathTex("3")
        t_4 = MathTex("4")
        t_m = MathTex("m")
        
        row1_elements = [t_idx, t_1, t_2, t_3, t_4, t_m]
        
        # Row 2: lim coeff, 1/2, 1/3, 1/4, 1/5, 1/(m+1)
        t_coeff = VGroup(MathTex(r"n \to \infty"), Text("求积系数", font_size=24)).arrange(RIGHT, buff=0.1)
        t_v1 = MathTex(r"\frac{1}{2}", color=YELLOW)
        t_v2 = MathTex(r"\frac{1}{3}", color=YELLOW)
        t_v3 = MathTex(r"\frac{1}{4}", color=YELLOW)
        t_v4 = MathTex(r"\frac{1}{5}", color=YELLOW)
        t_vm = MathTex(r"\frac{1}{m+1}", color=YELLOW)
        
        row2_elements = [t_coeff, t_v1, t_v2, t_v3, t_v4, t_vm]
        
        # 使用 MobjectTable 或者手动 VGroup 排版
        # 手动排版更灵活
        
        # 定义列宽
        col_widths = [2.5, 0.8, 0.8, 0.8, 0.8, 1.2]
        row_height = 1.0
        
        table_group = VGroup()
        
        # 绘制线条
        # 顶部粗线
        total_width = sum(col_widths)
        top_line = Line(LEFT * total_width/2, RIGHT * total_width/2).set_stroke(WHITE, 3)
        mid_line = Line(LEFT * total_width/2, RIGHT * total_width/2).set_stroke(WHITE, 1)
        bot_line = Line(LEFT * total_width/2, RIGHT * total_width/2).set_stroke(WHITE, 3)
        
        top_line.move_to(table_center + UP * row_height)
        mid_line.move_to(table_center)
        bot_line.move_to(table_center + DOWN * row_height)
        
        lines = VGroup(top_line, mid_line, bot_line)
        table_group.add(lines)
        
        # 放置元素
        # 计算每列中心 x
        current_x = table_center[0] - total_width/2
        col_centers_x = []
        for w in col_widths:
            col_centers_x.append(current_x + w/2)
            current_x += w
            
        row1_y = table_center[1] + row_height/2
        row2_y = table_center[1] - row_height/2
        
        # 添加元素到 group
        cells_row1 = []
        cells_row2 = []
        
        for i, (el1, el2) in enumerate(zip(row1_elements, row2_elements)):
            el1.scale(h_scale).move_to(np.array([col_centers_x[i], row1_y, 0]))
            el2.scale(h_scale).move_to(np.array([col_centers_x[i], row2_y, 0]))
            table_group.add(el1, el2)
            cells_row1.append(el1)
            cells_row2.append(el2)
            
        # 黄色矩形框 (初始在指数 2 的位置，即 index 2)
        # 列索引：0(Header), 1(Val=1), 2(Val=2), 3(Val=3), 4(Val=4), 5(Val=m)
        target_col_idx = 2 
        
        # 框住整列 (包括 row1 和 row2)
        # 高度 = 2 * row_height
        # 宽度 = col_widths[target_col_idx]
        
        highlight_box = Rectangle(
            width=col_widths[target_col_idx], 
            height=2 * row_height,
            color=BLUE,
            stroke_width=3,
            fill_opacity=0
        )
        highlight_box.move_to(np.array([col_centers_x[target_col_idx], table_center[1], 0]))
        
        self.play(Create(table_group), Create(highlight_box))
        
        # 3. 替换为动态版本 (Starts at p=2)
        # ------------------------------
        
        p_tracker = ValueTracker(2)
        
        # 动态公式
        def get_p_formula():
            p = p_tracker.get_value()
            if isinstance(p, (int, float)):
                p_int = int(round(p))
                p_str = str(p_int)
            else:
                p_str = str(p)
            
            # \frac{0^p + ... + n^p}{n^p + ... + n^p}
            return MathTex(
                r"\frac{0^{%s} + 1^{%s} + \cdots + n^{%s}}{n^{%s} + n^{%s} + \cdots + n^{%s}}" % 
                (p_str, p_str, p_str, p_str, p_str, p_str)
            ).scale(0.8).move_to(top_formula_group.get_center())

        dyn_formula = always_redraw(get_p_formula)
        
        # 动态图形
        new_graph_center = GRAPH_CENTER + shift_graph
        
        def get_p_graph():
            p = p_tracker.get_value()
            p_val = p if isinstance(p, (int, float)) else 2
            
            box_w, box_h = BLUE_BOX_WIDTH, BLUE_BOX_HEIGHT
            origin = new_graph_center + np.array([-box_w/2, -box_h/2, 0])
            
            # 曲线
            curve_points = [origin + np.array([t * box_w, (t**p_val) * box_h, 0]) for t in np.linspace(0, 1, 100)]
            
            curve_path = VMobject()
            curve_path.set_points_smoothly(curve_points)
            curve_path.set_stroke(WHITE, 2)
            
            # 面积
            poly_points = [origin, origin + np.array([box_w, 0, 0])]
            poly_points.extend(reversed(curve_points))
            
            area = Polygon(*poly_points)
            area.set_stroke(width=0)
            area.set_fill(WHITE, opacity=0.2)
            
            # 标签
            lbl_x = 0.6
            lbl_y = lbl_x ** p_val
            label_pos = origin + np.array([lbl_x * box_w, lbl_y * box_h, 0]) + np.array([0, 0.4, 0])
            
            if isinstance(p, (int, float)):
                p_int = int(round(p))
                label_tex = f"x^{{{p_int}}}"
            else:
                label_tex = f"x^{{{p}}}"
                
            label = MathTex(label_tex).scale(0.8)
            label.move_to(label_pos)
            
            return VGroup(area, curve_path, label)
            
        dyn_graph = always_redraw(get_p_graph)
        
        # 交换静态为动态
        self.add(dyn_formula, dyn_graph)
        self.remove(top_formula_group, current_graph_mobject)
        
        self.wait(1)
        
        # 4. 动画序列：2 -> 1 -> 3 -> 4 -> m
        # -------------------------------------
        
        # 定义移动函数
        def move_highlight(col_idx, p_val, run_time=1.0):
            self.play(
                highlight_box.animate.move_to(np.array([col_centers_x[col_idx], table_center[1], 0])),
                p_tracker.animate.set_value(p_val),
                run_time=run_time
            )
            self.wait(0.5)

        # 2 -> 1
        move_highlight(1, 1)
        
        # 1 -> 3
        move_highlight(3, 3)
        
        # 3 -> 4
        move_highlight(4, 4)
        
        # 4 -> m
        # 先移动框到 m 列 (col_idx=5)，同时 p_tracker 暂时不动或设为临界值
        # 然后手动替换为 m 状态
        
        # 用户要求：最后移动到最右边一列时，宽度增加 (因为该列 col_widths[5] = 1.2，比之前的 0.8 宽)
        # 我们使用 stretch_to_fit_width 来匹配该列宽度
        self.play(
            highlight_box.animate.move_to(np.array([col_centers_x[5], table_center[1], 0])).stretch_to_fit_width(col_widths[5]),
            run_time=1.0
        )
        
        # 5. 最终过渡到 'm'
        # --------------------------
        # 停止更新器
        dyn_formula.clear_updaters()
        dyn_graph.clear_updaters()
        
        # 手动创建 'm' 状态对象
        # 公式
        m_formula = MathTex(
            r"\frac{0^m + 1^m + \cdots + n^m}{n^m + n^m + \cdots + n^m}"
        ).scale(0.8).move_to(dyn_formula.get_center())
        
        # 图形 (保持 4 的形状或稍微平滑一点，只改变标签)
        box_w, box_h = BLUE_BOX_WIDTH, BLUE_BOX_HEIGHT
        origin = new_graph_center + np.array([-box_w/2, -box_h/2, 0])
        # 使用 p=4 或更高的形状作为通用 m
        p_val = 5 
        curve_points = [origin + np.array([t * box_w, (t**p_val) * box_h, 0]) for t in np.linspace(0, 1, 100)]
        curve_path = VMobject()
        curve_path.set_points_smoothly(curve_points)
        curve_path.set_stroke(WHITE, 2)
        poly_points = [origin, origin + np.array([box_w, 0, 0])]
        poly_points.extend(reversed(curve_points))
        area = Polygon(*poly_points)
        area.set_stroke(width=0)
        area.set_fill(WHITE, opacity=0.2)
        
        label_pos = dyn_graph[-1].get_center() # 使用最后的位置 (可能需要根据 p_val 调整)
        # 重新计算 label 位置
        lbl_x = 0.6
        lbl_y = lbl_x ** p_val
        label_pos = origin + np.array([lbl_x * box_w, lbl_y * box_h, 0]) + np.array([0, 0.4, 0])
        
        m_label = MathTex("x^m").scale(0.8).move_to(label_pos)
        m_graph = VGroup(area, curve_path, m_label)
        
        self.play(
            Transform(dyn_formula, m_formula),
            Transform(dyn_graph, m_graph),
            run_time=1.0
        )
        
        self.wait(3)

        self.play(
            FadeOut(table_group),
            FadeOut(highlight_box),
            FadeOut(dyn_graph),
            FadeOut(blue_box),
            run_time=1.0
        )

        graph_center_frac = np.array([4.4, 0, 0])
        formula_pos = dyn_formula.get_center()

        sqrt_formula = MathTex(
            r"\frac{\sqrt{0}+\sqrt{1}+\cdots+\sqrt{n}}{\sqrt{n}+\sqrt{n}+\cdots+\sqrt{n}}"
        ).scale(0.8).move_to(formula_pos)
        m_half_label = MathTex(r"m=\frac{1}{2}").scale(0.8)
        m_half_label.next_to(sqrt_formula, LEFT, buff=0.3)

        self.play(
            Transform(dyn_formula, sqrt_formula),
            Write(m_half_label),
            run_time=1.2
        )

        def create_graph_content_power(n, p, center):
            box_w, box_h = BLUE_BOX_WIDTH, BLUE_BOX_HEIGHT
            origin = center + np.array([-box_w/2, -box_h/2, 0])
            rects = VGroup()
            dx = box_w / n
            for k in range(n + 1):
                h = box_h * (k / n) ** p
                rect = Rectangle(width=dx, height=h if h > 1e-6 else 1e-6)
                rect.set_stroke(WHITE, 2)
                rect.set_fill(opacity=0)
                rect.move_to(origin + np.array([k*dx + dx/2, h/2, 0]))
                rects.add(rect)
            return rects

        def create_smooth_curve_power(p, center, show_label=False):
            box_w, box_h = BLUE_BOX_WIDTH, BLUE_BOX_HEIGHT
            origin = center + np.array([-box_w/2, -box_h/2, 0])
            curve_points = [origin + np.array([t * box_w, (t**p) * box_h, 0]) for t in np.linspace(0, 1, 100)]
            curve_path = VMobject()
            curve_path.set_points_smoothly(curve_points)
            curve_path.set_stroke(WHITE, 2)
            poly_points = [origin, origin + np.array([box_w, 0, 0])]
            poly_points.extend(reversed(curve_points))
            area = Polygon(*poly_points)
            area.set_stroke(width=0)
            area.set_fill(WHITE, opacity=0.2)
            if show_label:
                label_pos = origin + np.array([0.6 * box_w, (0.6 ** p) * box_h, 0]) + np.array([0, 0.4, 0])
                label = MathTex(r"\sqrt{x}").scale(0.8)
                label.move_to(label_pos)
                return VGroup(area, curve_path, label)
            return VGroup(area, curve_path)

        def build_sqrt_row(n):
            label = MathTex(f"n={n}").scale(0.8)
            num_terms = " + ".join([rf"\sqrt{{{k}}}" for k in range(n + 1)])
            den_terms = " + ".join([rf"\sqrt{{{n}}}" for _ in range(n + 1)])
            eq = MathTex(rf"\frac{{{num_terms}}}{{{den_terms}}}").scale(0.8)
            return VGroup(label, eq)

        row1_half = build_sqrt_row(1)
        row2_half = build_sqrt_row(2)
        row3_half = build_sqrt_row(3)

        row1_half[0].move_to(np.array([left_align_x, start_y, 0]))
        row1_half[1].next_to(row1_half[0], RIGHT, buff=0.5)

        row2_half[0].move_to(np.array([left_align_x, start_y - line_spacing, 0]))
        row2_half[1].next_to(row2_half[0], RIGHT, buff=0.5)

        row3_half[0].move_to(np.array([left_align_x, start_y - line_spacing * 2, 0]))
        row3_half[1].next_to(row3_half[0], RIGHT, buff=0.5)

        blue_box_half = Rectangle(width=BLUE_BOX_WIDTH, height=BLUE_BOX_HEIGHT).move_to(graph_center_frac)
        blue_box_half.set_stroke(BLUE, 2)
        blue_box_half.set_fill(opacity=0)

        graph_n2_half = create_graph_content_power(2, 0.5, graph_center_frac)
        current_graph_half = graph_n2_half

        self.play(
            Write(row1_half),
            Write(row2_half),
            Write(row3_half),
            FadeIn(blue_box_half),
            FadeIn(current_graph_half),
            run_time=1.2
        )

        rows_half_queue = [build_sqrt_row(n) for n in range(4, 6)]
        row_ellipsis = VGroup(MathTex(r"\vdots").scale(0.8), MathTex(r"").scale(0.8))
        row_infty = VGroup(MathTex(r"n\to\infty").scale(0.8), MathTex(r"").scale(0.8))
        rows_half_queue.extend([row_ellipsis, row_infty])

        current_rows_half = [row1_half, row2_half, row3_half]
        row_to_n = {row1_half: 1, row2_half: 2, row3_half: 3}
        for idx, r in enumerate(rows_half_queue[:2], start=4):
            row_to_n[r] = idx

        smooth_curve_half = None
        smooth_curve_started = False

        for next_row in rows_half_queue:
            next_row[0].move_to(np.array([left_align_x, start_y - 3 * line_spacing, 0]))
            next_row[1].next_to(next_row[0], RIGHT, buff=0.5)
            next_row.set_opacity(0)
            self.add(next_row)

            target_row = current_rows_half[1]

            top_row = current_rows_half.pop(0)
            move_anims = [row.animate.shift(UP * line_spacing) for row in current_rows_half]
            enter_anim = next_row.animate.shift(UP * line_spacing).set_opacity(1)
            exit_anim = top_row.animate.shift(UP * line_spacing).set_opacity(0)

            animations = [exit_anim, *move_anims, enter_anim]

            if not smooth_curve_started and target_row in row_to_n:
                target_n = row_to_n[target_row]
                new_graph = create_graph_content_power(target_n, 0.5, graph_center_frac)
                animations.append(Transform(current_graph_half, new_graph))

            self.play(*animations, run_time=1.2, rate_func=linear)

            self.remove(top_row)
            current_rows_half.append(next_row)

            if next_row is row_infty and not smooth_curve_started:
                accel_ns = [6, 8, 12, 20, 40]
                accel_rt = 0.6
                for n_val in accel_ns:
                    accel_rt = max(0.12, accel_rt * 0.7)
                    new_graph = create_graph_content_power(n_val, 0.5, graph_center_frac)
                    self.play(Transform(current_graph_half, new_graph), run_time=accel_rt, rate_func=linear)
                smooth_curve_half = create_smooth_curve_power(0.5, graph_center_frac, show_label=True)
                self.play(Transform(current_graph_half, smooth_curve_half), run_time=1.2, rate_func=linear)
                smooth_curve_started = True

        inf_row_half = row_infty
        shift_delta = -inf_row_half.get_y()
        self.play(
            *[
                row.animate.shift(UP * shift_delta).set_opacity(1 if row is inf_row_half else 0)
                for row in current_rows_half
            ],
            run_time=1.0,
            rate_func=linear
        )

        self.play(
            FadeOut(inf_row_half),
            run_time=0.8
        )

        highlight_box.move_to(np.array([col_centers_x[5], table_center[1], 0]))
        highlight_box.stretch_to_fit_width(col_widths[5])
        self.play(
            FadeIn(table_group),
            FadeIn(highlight_box),
            run_time=1.0
        )

        new_col_width = 0.9
        new_col_center_x = col_centers_x[1] - col_widths[1] / 2 - new_col_width / 2

        right_edge_x = table_center[0] + total_width / 2
        new_total_width = total_width + new_col_width
        new_left_edge_x = right_edge_x - new_total_width

        new_top_line = Line(
            np.array([new_left_edge_x, table_center[1] + row_height, 0]),
            np.array([right_edge_x, table_center[1] + row_height, 0])
        ).set_stroke(WHITE, 3)
        new_mid_line = Line(
            np.array([new_left_edge_x, table_center[1], 0]),
            np.array([right_edge_x, table_center[1], 0])
        ).set_stroke(WHITE, 1)
        new_bot_line = Line(
            np.array([new_left_edge_x, table_center[1] - row_height, 0]),
            np.array([right_edge_x, table_center[1] - row_height, 0])
        ).set_stroke(WHITE, 3)

        new_head = MathTex(r"\frac{1}{2}").scale(h_scale)
        new_head.move_to(np.array([new_col_center_x, row1_y, 0]))
        new_coeff = MathTex(r"\frac{2}{3}", color=YELLOW).scale(h_scale)
        new_coeff.move_to(np.array([new_col_center_x, row2_y, 0]))

        self.play(
            Transform(top_line, new_top_line),
            Transform(mid_line, new_mid_line),
            Transform(bot_line, new_bot_line),
            t_idx.animate.shift(LEFT * new_col_width),
            t_coeff.animate.shift(LEFT * new_col_width),
            highlight_box.animate.move_to(np.array([new_col_center_x, table_center[1], 0])).stretch_to_fit_width(new_col_width),
            FadeIn(new_head),
            FadeIn(new_coeff),
            run_time=1.2
        )

        table_group.add(new_head, new_coeff)
