from manim import *
import random
import math

class WallisRandomWalk(Scene):
    def construct(self):
        # Configuration
        NUM_PARTICLES = 500  # Number of random walkers
        TOTAL_STEPS = 100    # Total number of steps to simulate
        STEP_TIME = 0.05     # Time per step in seconds
        
        # 1. Setup Axes
        # X-axis: Time (Steps), Y-axis: Position
        axes = Axes(
            x_range=[0, TOTAL_STEPS + 5, 10],
            y_range=[-25, 25, 5],
            x_length=12,
            y_length=7,
            axis_config={"include_numbers": False, "tip_shape": StealthTip},
        ).center()
        
        # Add labels manually for better control
        x_label = axes.get_x_axis_label(r"")
        
        # Hide Y axis
        axes.y_axis.set_opacity(0)
        
        # Highlight the origin line (y=0)
        start_pt = axes.c2p(0, 0)
        end_pt = axes.c2p(TOTAL_STEPS, 0)
        origin_line = Line(start_pt, end_pt, color=BLUE, stroke_opacity=0.5)
        
        self.add(axes, x_label, origin_line)
        
        # 2. Particle System
        # We will use VMobjects for paths. 
        # Pre-generating data to ensure performance during animation
        paths_data = []
        for _ in range(NUM_PARTICLES):
            path = [0] # Start at 0
            current_y = 0
            for _ in range(TOTAL_STEPS):
                step = random.choice([1, -1])
                current_y += step
                path.append(current_y)
            paths_data.append(path)
            
        # Create VMobjects for lines
        # Start with just the first point
        lines = VGroup()
        for _ in range(NUM_PARTICLES):
            l = VMobject()
            l.set_points_as_corners([axes.c2p(0, 0), axes.c2p(0, 0)])
            l.set_stroke(WHITE, width=1, opacity=0.15)
            lines.add(l)
            
        self.add(lines)
        
        # 3. Info Display
        # Top right corner stats
        step_counter = Integer(0).set_color(YELLOW)
        step_label = Text("步数: ").scale(0.7).next_to(step_counter, LEFT)
        step_group = VGroup(step_label, step_counter).to_corner(UL)
        
        return_counter = Integer(0).set_color(GREEN)
        return_label = Text("回归原点数: ").scale(0.7).next_to(return_counter, LEFT)
        return_group = VGroup(return_label, return_counter).next_to(step_group, DOWN, aligned_edge=LEFT)
        
        ratio_decimal = DecimalNumber(0, num_decimal_places=4).set_color(BLUE)
        ratio_label = MathTex("P_{2n} = ").scale(0.8).next_to(ratio_decimal, LEFT)
        ratio_group = VGroup(ratio_label, ratio_decimal).next_to(return_group, DOWN, aligned_edge=LEFT)

        # Theoretical probability using Wallis/Stirling approximation: 1/sqrt(pi*n)
        # Note: P(S_2n=0) ~ 1/sqrt(pi*n)
        theory_decimal = DecimalNumber(0, num_decimal_places=4).set_color(RED)
        theory_label = MathTex(r"\frac{1}{\sqrt{\pi n}} \approx ").scale(0.8).next_to(theory_decimal, LEFT)
        theory_group = VGroup(theory_label, theory_decimal).next_to(ratio_group, DOWN, aligned_edge=LEFT)
        
        self.add(step_group, return_group, ratio_group, theory_group)
        
        # 4. Animation Loop
        # Highlight style for returning paths
        highlight_color = BLUE_A  # Softer blue
        normal_color = WHITE
        
        # Helper for theoretical value
        def get_theory_val(step):
            if step < 2: return 0
            n = step / 2
            return 1 / math.sqrt(math.pi * n)

        # Helper for clipping
        def clip(val, min_val, max_val):
            return max(min_val, min(val, max_val))

        for step_idx in range(1, TOTAL_STEPS + 1):
            # Update Counters
            step_counter.set_value(step_idx)
            
            # Count actual returns
            at_zero = sum(1 for i in range(NUM_PARTICLES) if paths_data[i][step_idx] == 0)
            return_counter.set_value(at_zero)
            ratio_decimal.set_value(at_zero / NUM_PARTICLES)
            
            # Theoretical value smooth display
            theory_decimal.set_value(get_theory_val(step_idx))
            
            # Animate lines growing
            for i, line in enumerate(lines):
                new_y = paths_data[i][step_idx]
                line.add_points_as_corners([axes.c2p(step_idx, new_y)])
                
                # Dynamic opacity based on distance to zero
                dist_to_zero = abs(new_y)
                new_opacity = clip(0.4 / (dist_to_zero + 1), 0.05, 0.4)
                
                # Check return to origin
                if step_idx % 2 == 0 and new_y == 0:
                    line.set_stroke(color=highlight_color, opacity=0.6, width=1.5)
                    line.set_z_index(10) # Bring to front
                else:
                    line.set_stroke(color=normal_color, opacity=new_opacity, width=1)
                    line.set_z_index(0)

            self.wait(0.03) # Slightly faster
            
        # Final pause to admire
        self.wait(2)
        
        # 5. Conclusion / Wallis Connection
        # Highlight that the theoretical curve 1/sqrt(pi*n) fits the data
        
        # Draw the theoretical envelope?
        # Maybe just text explanation.
        


        self.wait(2)

