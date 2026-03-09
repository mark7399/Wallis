from manim import *

class CircleToRectangle(Scene):
    def construct(self):
        # Configuration
        radius = 2.0
        num_sectors = 96
        d_theta = TAU / num_sectors
        
        # Colors
        colors = [BLUE_D, BLUE_E]
        
        # Create sectors for the circle
        sectors = VGroup()
        for i in range(num_sectors):
            angle = i * d_theta
            sector = AnnularSector(
                inner_radius=0,
                outer_radius=radius,
                angle=d_theta,
                start_angle=angle,
                fill_opacity=1,
                stroke_width=0.5,
                stroke_color=WHITE,
                color=colors[i % 2]
            )
            sectors.add(sector)
            
        # Center the circle
        sectors.move_to(ORIGIN)
        
        # 1. Show the circle
        self.play(DrawBorderThenFill(sectors), run_time=1.0)
        
        # Show radius r initially
        r_line = Line(ORIGIN, RIGHT * radius, color=YELLOW)
        r_label = MathTex("r").next_to(r_line, UP)
        self.play(Create(r_line), Write(r_label), run_time=0.5)
        self.wait(0.5)
        
        # 2. Transform to rectangle
        # We need to calculate the target positions for each sector
        # We'll arrange them such that they interlock.
        
        # Create a target VGroup
        rect_sectors = VGroup()
        
        # Width of the arc part of one sector
        sector_width = radius * d_theta 
        
        # Total width of the arrangement
        total_width = (num_sectors / 2) * sector_width
        start_x = -total_width / 2
        
        # Define the target line for r (Leftmost edge of the rectangle)
        # The leftmost sector is index 0 (Even, Tip Down).
        # Its center x is start_x + sector_width/4
        # Its Tip is at y = -radius/2.
        # Its Left Edge goes from Tip to Top-Left of Arc.
        # For N=96, it's very close to vertical.
        # Let's approximate the target r line as the vertical line at the left end.
        target_r_line = Line(
            [start_x, -radius/2, 0], 
            [start_x, radius/2, 0], 
            color=YELLOW
        )
        target_r_label = MathTex("r").next_to(target_r_line, LEFT)
        
        for i in range(num_sectors):
            # Create a copy to serve as the target state
            target_sector = sectors[i].copy()
            
            # Rotate to vertical
            if i % 2 == 0:
                # Bottom row (Tips Down, Arcs Up)
                # Angle should be 90 degrees
                change = PI/2 - (i * d_theta + d_theta/2)
                target_sector.rotate(change, about_point=ORIGIN)
                
                # x position
                x_pos = start_x + (i * sector_width / 2) + sector_width/4
                
                # y position
                # Tip at -radius/2. Current Tip at ORIGIN.
                shift_vec = np.array([x_pos, -radius/2, 0]) - ORIGIN
                target_sector.shift(shift_vec)
                
            else:
                # Top row (Tips Up, Arcs Down)
                # Angle should be -90 degrees
                change = -PI/2 - (i * d_theta + d_theta/2)
                target_sector.rotate(change, about_point=ORIGIN)
                
                # x position
                x_pos = start_x + (i * sector_width / 2) + sector_width/4
                
                # y position
                # Tip at radius/2.
                shift_vec = np.array([x_pos, radius/2, 0]) - ORIGIN
                target_sector.shift(shift_vec)

            rect_sectors.add(target_sector)
            
        # Group centering
        rect_center = rect_sectors.get_center()
        rect_sectors.shift(-rect_center) # Center the rectangle at ORIGIN
        target_r_line.shift(-rect_center)
        target_r_label.next_to(target_r_line, LEFT)
        
        # Animate the movement
        # We transform sectors -> rect_sectors
        # And r_line -> target_r_line
        # And r_label -> target_r_label
        
        # Use ReplacementTransform so we can work with the new objects (rect_sectors, etc.) explicitly later
        self.play(
            ReplacementTransform(sectors, rect_sectors),
            ReplacementTransform(r_line, target_r_line),
            ReplacementTransform(r_label, target_r_label),
            run_time=2.0, 
            path_arc=PI/2
        )
        self.wait(0.5)
        
        # 3. Add Labels
        # Width C/2
        # Brace for width
        brace_c = Brace(rect_sectors, direction=DOWN)
        label_c = brace_c.get_tex("C/2")
        
        self.play(
            GrowFromCenter(brace_c),
            Write(label_c),
            run_time=1.0
        )
        
        self.wait(0.5)
        
        # 4. Show formula and transform to perfect rectangle (Total 3s)
        # Formula: S_circle = C/2 * r
        equation = MathTex("S_{\\circ}", "=", "\\frac{C}{2}", "\\cdot", "r")
        equation.next_to(rect_sectors, UP, buff=0.5)
        
        # Perfect rectangle
        # Width = radius * PI, Height = radius
        true_rect = Rectangle(
            width=radius * PI,
            height=radius,
            fill_color=BLUE,
            fill_opacity=1,
            stroke_width=0
        )
        true_rect.move_to(rect_sectors)
        
        # Animate
        # We transform the jagged rect_sectors into the smooth true_rect
        # And write the equation at the same time
        self.play(
            ReplacementTransform(rect_sectors, true_rect),
            Write(equation),
            run_time=3.0
        )
        
        self.wait(1.0)
        
        # 5. Highlight C and transform
        # The equation is: S_circle = C/2 * r
        # indices: 0: S_circ, 1: =, 2: C/2, 3: dot, 4: r
        
        # To be safe, let's just color the 'C' part yellow.
        # The term "\\frac{C}{2}" is equation[2].
        # In equation[2], the C is typically the first element (numerator).
        c_char = equation[2][0] 
        
        # 1 sec wait
        self.wait(1.0)
        
        # Next 1 sec: C becomes yellow AND rectangle/labels transform to circle
        # Also other formula parts fade out simultaneously? 
        # User said "While C becomes yellow, transform all graphics below to circle".
        # And "Then wait 3s".
        # It implies fading other parts might happen at same time or simply C becomes yellow and stays, others fade.
        # Let's do everything in one big animation block:
        # 1. C -> Yellow
        # 2. Other formula parts -> FadeOut
        # 3. Geometry (Rect, etc) -> Transform to Circle
        
        # equation parts to fade: 0, 1, 3, 4, and parts of 2 (bar, 2)
        to_fade = VGroup(
            equation[0], equation[1], equation[3], equation[4],
            equation[2][1:]
        )
        
        # Target Circle
        target_circle = Circle(radius=radius, color=BLUE)
        target_circle.move_to(ORIGIN) 
        
        # Geometry group on screen
        geometry_group_on_screen = VGroup(
            true_rect,
            target_r_line, 
            target_r_label,
            brace_c, 
            label_c
        )
        
        self.play(
            c_char.animate.set_color(YELLOW),
            FadeOut(to_fade),
            ReplacementTransform(geometry_group_on_screen, target_circle),
            run_time=1.0
        )
        
        # "After completion wait 3 seconds"
        self.wait(3.0)
        
        # 6. Fade out yellow C, draw 4 random circles (Total 1s)
        # Create 4 circles with decreasing radius relative to blue circle
        # Blue circle radius is 'radius' (2.0)
        radii = [1.5, 1.2, 0.8, 0.5]
        cols = [RED, GREEN, ORANGE, PURPLE]
        circles = VGroup()
        # Random positions? User said "positions different"
        positions = [UP*2 + LEFT*3, DOWN*2 + RIGHT*3, UP*2 + RIGHT*2, DOWN*2 + LEFT*2]
        
        for r, c, p in zip(radii, cols, positions):
            circ = Circle(radius=r, color=c)
            circ.move_to(p)
            circles.add(circ)
            
        self.play(
            FadeOut(c_char),
            FadeOut(target_circle), # Assuming we also remove the blue circle? User said "draw 4 circles", implying new scene state.
            *[Create(circ) for circ in circles],
            run_time=1.0
        )
        
        # 7. Move circles to center (1s)
        self.play(
            *[circ.animate.move_to(ORIGIN) for circ in circles],
            run_time=1.0
        )
        self.wait(1.0)
        
        # 8. Clear screen, draw 2 circles (Left/Right) (1s)
        self.play(
            FadeOut(circles),
            run_time=0.5
        )
        
        # Circle 1 (Left)
        c1_radius = 1.5
        c1_color = RED
        circle1 = Circle(radius=c1_radius, color=c1_color)
        circle1.shift(LEFT * 3)
        
        # Labels for Circle 1
        # C1 (Circumference label) - maybe on top
        label_C1 = MathTex("C_1", color=c1_color).next_to(circle1, UP)
        # d1 (Diameter)
        line_d1 = Line(circle1.get_left(), circle1.get_right(), color=c1_color)
        label_d1 = MathTex("d_1", color=c1_color).next_to(line_d1, DOWN)
        
        # Circle 2 (Right)
        c2_radius = 1.0
        c2_color = GREEN
        circle2 = Circle(radius=c2_radius, color=c2_color)
        circle2.shift(RIGHT * 3)
        
        # Labels for Circle 2
        label_C2 = MathTex("C_2", color=c2_color).next_to(circle2, UP)
        line_d2 = Line(circle2.get_left(), circle2.get_right(), color=c2_color)
        label_d2 = MathTex("d_2", color=c2_color).next_to(line_d2, DOWN)
        
        self.play(
            Create(circle1), Write(label_C1), Create(line_d1), Write(label_d1),
            Create(circle2), Write(label_C2), Create(line_d2), Write(label_d2),
            run_time=1.0
        )

        tex_template = TexTemplate()
        tex_template.add_to_preamble(r"\usepackage{xcolor}")

        equation_ratio = MathTex(
            r"\frac{\textcolor{red}{C_1}}{\textcolor{green}{C_2}}=\frac{\textcolor{red}{d_1}}{\textcolor{green}{d_2}}",
            tex_template=tex_template,
        )
        
        equation_ratio.to_edge(DOWN, buff=1.0)
        
        self.play(Write(equation_ratio), run_time=2.0)
        self.wait(2.0)
        
        # 10. Swap C2 and d1 (2s)
        # C1/d1 = C2/d2
        # Target equation
        target_eq = MathTex(
            r"\frac{\textcolor{red}{C_1}}{\textcolor{red}{d_1}}=\frac{\textcolor{green}{C_2}}{\textcolor{green}{d_2}}",
            tex_template=tex_template,
        )
        target_eq.move_to(equation_ratio)
        
        # Animate swap
        self.play(
            ReplacementTransform(equation_ratio, target_eq),
            run_time=1.5
        )
        self.wait(1.0)
        
        # 11. Add = constant (1s)
        final_eq_step1 = MathTex(
            r"\frac{\textcolor{red}{C_1}}{\textcolor{red}{d_1}}=\frac{\textcolor{green}{C_2}}{\textcolor{green}{d_2}}=\text{constant}",
            tex_template=tex_template,
        )
        
        final_eq_step1.move_to(target_eq)
        
        self.play(
            ReplacementTransform(target_eq, final_eq_step1),
            run_time=1.0
        )
        
        # 12. Replace "constant" with yellow pi (1s)
        final_eq_pi = MathTex(
            r"\frac{\textcolor{red}{C_1}}{\textcolor{red}{d_1}}=\frac{\textcolor{green}{C_2}}{\textcolor{green}{d_2}}=\textcolor{yellow}{\pi}",
            tex_template=tex_template,
        )
        
        final_eq_pi.move_to(final_eq_step1)
        
        self.play(
            ReplacementTransform(final_eq_step1, final_eq_pi),
            run_time=1.5
        )
        
        self.wait(1.0)
        
        self.play(
            FadeOut(
                VGroup(
                    circle1,
                    label_C1,
                    line_d1,
                    label_d1,
                    circle2,
                    label_C2,
                    line_d2,
                    label_d2,
                    final_eq_pi,
                )
            ),
            run_time=1.0,
        )
        
        # 13. Area formula derivation
        # Show pi*r = C/2 and S_circle = (C/2)*r
        pi_eq = MathTex(r"\pi", "r", "=", r"\frac{C}{2}", tex_template=tex_template)
        pi_eq.set_color_by_tex(r"\pi", YELLOW)
        pi_eq.to_edge(UP, buff=1.2)
        
        area_eq = MathTex(
            r"S_{\circ}",
            "=",
            r"\frac{C}{2}",
            r"\cdot",
            "r",
            tex_template=tex_template,
        )
        area_eq.next_to(pi_eq, DOWN, buff=1.0)
        
        self.play(
            Write(pi_eq),
            Write(area_eq),
            run_time=1.0,
        )
        self.wait(1.0)
        
        # Animate substitution: Move pi*r to C/2 in area_eq
        # We'll transform area_eq into S_circ = pi * r * r
        area_eq_sub = MathTex(
            r"S_{\circ}",
            "=",
            r"\pi",
            "r",
            r"\cdot",
            "r",
            tex_template=tex_template,
        )
        area_eq_sub.set_color_by_tex(r"\pi", YELLOW)
        area_eq_sub.move_to(area_eq)

        # To make it look like pi*r moves to C/2:
        # We can animate pi_eq[0:2] moving to area_eq[2]
        self.play(
            pi_eq[0:2].animate.move_to(area_eq[2]),
            FadeOut(pi_eq[2:]),
            ReplacementTransform(area_eq, area_eq_sub),
            run_time=1.5
        )
        
        # Simplify to pi*r^2
        area_eq_final = MathTex(r"S_{\circ}", "=", r"\pi", r"r^2", tex_template=tex_template)
        area_eq_final.set_color_by_tex(r"\pi", YELLOW)
        area_eq_final.move_to(area_eq_sub)
        
        self.play(
            FadeOut(pi_eq[0:2]), # Remove the moving part
            ReplacementTransform(area_eq_sub, area_eq_final),
            run_time=1.0
        )
        
        self.wait(1.0)
        
        # Add = (pi/4)*d^2 to the right
        # We want: S_circ = pi*r^2 = (pi/4)*d^2
        area_eq_with_d = MathTex(
            r"S_{\circ}",
            "=",
            r"\pi",
            r"r^2",
            "=",
            r"\textcolor{yellow}{\frac{\pi}{4}}",
            "d^2",
            tex_template=tex_template,
        )
        # pi in pi*r^2 should also be yellow
        area_eq_with_d[2].set_color(YELLOW)
        area_eq_with_d.move_to(area_eq_final)
        
        self.play(
            ReplacementTransform(area_eq_final, area_eq_with_d),
            run_time=1.0
        )
        
        self.wait(3.0)

