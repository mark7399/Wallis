from manim import *

class Power4EquationScene(MovingCameraScene):
    def construct(self):
        # 1. Grid Background
        # Peak 16. Use y_range=[-20, 20].
        
        grid = NumberPlane(
            x_range=[-20, 20, 1], 
            y_range=[-20, 20, 2], # Step 2 for cleaner grid
            x_length=14,
            y_length=8,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 2,
                "stroke_opacity": 0.3
            }
        )
        self.add(grid) 
        
        # 2. Draw Graph y = (4 - x^2)^2
        # Peak 16. Fits in [-20, 20].
        
        graph = grid.plot(lambda x: (4 - x**2)**2, color=BLUE, stroke_opacity=0.8, x_range=[-2.5, 2.5])
        
        self.play(Create(graph), run_time=1.5)
        self.wait(0.5)
        
        # 3. Camera Move
        self.play(
            self.camera.frame.animate.shift(RIGHT * 2),
            run_time=1.5
        )
        self.wait(0.5)
        
        # 4. Write Equation
        equation = MathTex("y", "=", "(R^2 - x^2)^2", font_size=48)
        
        # Position
        equation.move_to(grid.c2p(4, 5)) # y=5 in grid units (1/4 height)
        
        self.play(Write(equation))
        self.wait(2)
