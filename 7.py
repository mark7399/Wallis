from manim import *

class Power4EquationScene(MovingCameraScene):
    def construct(self):
        # 1. Grid Background
        # Peak 256. Use y_range=[-50, 300, 50].
        
        grid = NumberPlane(
            x_range=[-20, 20, 1], 
            y_range=[-50, 300, 50], 
            x_length=14,
            y_length=8,
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 2,
                "stroke_opacity": 0.3
            }
        )
        self.add(grid) 
        
        # 2. Draw Graph y = (4 - x^2)^4
        # Peak 256.
        # Limiting x_range to [-2.9, 2.9] to avoid extremely large values that confuse renderer or look like vertical lines off-screen.
        # Within [-2.9, 2.9], max y is around (4 - 2.9^2)^4 = (4 - 8.41)^4 = (-4.41)^4 ~ 344.
        # This covers the grid range well.
        
        graph = grid.plot(lambda x: (4 - x**2)**4, color=BLUE, stroke_opacity=0.8, x_range=[-2.9, 2.9])
        
        self.play(Create(graph), run_time=1.5)
        self.wait(0.5)
        
        # 3. Camera Move
        self.play(
            self.camera.frame.animate.shift(RIGHT * 2),
            run_time=1.5
        )
        self.wait(0.5)
        
        # 4. Write Equation
        equation = MathTex("y", "=", "(R^2 - x^2)^4", font_size=48)
        
        # Position
        equation.move_to(grid.c2p(4, 100)) # y=100 in grid units
        
        self.play(Write(equation))
        self.wait(2)
