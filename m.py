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
                # Top formula moves left
                # top_formula_group is defined earlier
                
                # New limit object: = 1/3 + 1/6n
                limit_eq = MathTex(r"= \frac{1}{3} + \frac{1}{6n}")
                limit_eq[0][1:4].set_color(YELLOW) # 1/3
                limit_eq[0][4].set_color(WHITE) # +
                limit_eq[0][5:].set_color(WHITE) # 1/6n
                
                # Calculate target position for top_formula_group
                # Shift left by 2.0 units
                shift_vec = LEFT * 1.0
                
                # Animate shift
                animations.append(top_formula_group.animate.shift(shift_vec))
                
                # Position limit_eq relative to the TARGET position of top_formula_group
                # We can't use next_to on the animating object easily.
                # So we calculate current position + shift.
                # top_formula_group center will be at current_center + shift_vec
                # But next_to uses bounding box.
                # Let's try to just move limit_eq to where top_formula_group WILL be.
                # top_formula_group is at UP edge.
                
                # Let's approximate: 
                # Move limit_eq to expected position manually.
                # Or just animate it moving in? No, user said "show". Write or FadeIn.
                
                # Let's use a dummy copy to find the position
                dummy_top = top_formula_group.copy().shift(shift_vec)
                limit_eq.next_to(dummy_top, RIGHT, buff=0.2)
                
                animations.append(Write(limit_eq))
            
            self.play(*animations, run_time=1.5, rate_func=linear)
            
            self.remove(top_row)
            current_rows.append(next_row)
            
        self.wait(3)