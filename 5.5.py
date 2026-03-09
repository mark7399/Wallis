from manim import *

class Power3HalfEquationScene(MovingCameraScene):
    def construct(self):
        # 1. Grid Background
        # Y range needs to fit peak 8. Standard is [-4, 4].
        # Let's use y_length to squash Y axis visually or just set larger range.
        # If we set y_range=[-10, 10, 1], it fits.
        
        grid = NumberPlane(
            x_range=[-20, 20, 1], 
            y_range=[-10, 10, 1],
            x_length=14, # Standard width
            y_length=8,  # Standard height
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 2,
                "stroke_opacity": 0.3
            }
        )
        # By changing y_range to [-10, 10] with same y_length, we effectively zoom out Y axis.
        # 1 unit in Y is now smaller.
        
        self.add(grid) 
        
        # 2. Draw Graph y = (4 - x^2)^(1.5)
        # Peak at 8. In [-10, 10] grid, 8 is near top. Perfect.
        
        graph = grid.plot(lambda x: (4 - x**2)**1.5, color=BLUE, stroke_opacity=0.8, x_range=[-2, 2])
        
        self.play(Create(graph), run_time=1.5)
        self.wait(0.5)
        
        # 3. Camera Move
        self.play(
            self.camera.frame.animate.shift(RIGHT * 2),
            run_time=1.5
        )
        self.wait(0.5)
        
        # 4. Write Equation
        equation = MathTex("y", "=", "(R^2 - x^2)^{3/2}", font_size=48)
        
        # Position: 
        # Grid center is 0. Camera moved to 2. Screen center is x=2.
        # Top of screen is y=5 (since range is -10 to 10 over height, but camera height is standard... wait)
        # MovingCameraScene default frame height is 8.
        # NumberPlane y_length=8 maps y_range [-10, 10].
        # So y=10 is at top edge (4 units up from center).
        # Equation at y=2 in grid coords means 2/10 * 4 = 0.8 units up from center. Safe.
        
        equation.move_to(grid.c2p(4, 2)) # Use grid coordinates to be safe
        
        self.play(Write(equation))
        self.wait(2)
