from manim import *

class ParabolaEquationScene(MovingCameraScene):
    def construct(self):
        # 1. Grid Background
        grid = NumberPlane(
            x_range=[-20, 20, 1], 
            y_range=[-10, 10, 1],
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 2,
                "stroke_opacity": 0.3
            }
        )
        self.add(grid) 
        
        # 2. Draw Graph y = R^2 - x^2
        # Assuming R = 2 for consistency with previous circle radius
        # y = 4 - x^2
        
        graph = grid.plot(lambda x: 4 - x**2, color=BLUE, stroke_opacity=0.8, x_range=[-3, 3])
        # x_range [-3, 3] covers the visible part well since at x=3, y=-5
        
        self.play(Create(graph), run_time=1.5)
        self.wait(0.5)
        
        # 3. Camera Move
        self.play(
            self.camera.frame.animate.shift(RIGHT * 2),
            run_time=1.5
        )
        self.wait(0.5)
        
        # 4. Write Equation
        # y = R^2 - x^2
        equation = MathTex("y", "=", "R^2", "-", "x^2", font_size=48)
        
        # Position: To the right of the graph.
        # Camera center is (2, 0).
        # Parabola peak is at (0, 4). Crosses x axis at +/- 2.
        # Graph occupies central-left part.
        # Let's put equation at x=4, y=2 similar to previous scene
        equation.move_to([4, 2, 0])
        
        self.play(Write(equation))
        self.wait(2)
