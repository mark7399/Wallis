from manim import *

class GridScene(Scene):
    def construct(self):
        self.camera.background_color = "#16161d"
        # Create a number plane (2D grid) covering the whole screen
        grid = NumberPlane(
            x_range=[-20, 20],
            y_range=[-15, 15],
            background_line_style={
                "stroke_color": GREY,
                "stroke_width": 1,
                "stroke_opacity": 0.5,
            },
        )
        
        # Move the origin to (-4.5, -2.5)
        grid.shift(LEFT * 4.5 + DOWN * 2.5)
        
        # Add the grid to the scene
        self.add(grid)
        
        # Create a white 1/4 arc with radius 5 at the new origin
        arc = Arc(
            radius=5,
            start_angle=0,
            angle=PI / 2,
            color=WHITE,
            stroke_width=3
        )
        # Position the arc at the shifted origin
        arc.shift(LEFT * 4.5 + DOWN * 2.5)
        
        # Add the arc to the scene
        self.add(arc)
        
        # --- Animation Part ---
        # Define the origin point explicitly for calculations
        origin_point = LEFT * 4.5 + DOWN * 2.5
        
        # l1: Radius from (0,0) to (0,5), initially at PI/2 (along Y axis)
        # We use a ValueTracker to control the angle (from PI/2 down to 0)
        angle_tracker = ValueTracker(PI / 2)
        
        # Create l1 line
        l1 = Line(
            origin_point, 
            origin_point + UP * 5, 
            color=WHITE, 
            stroke_width=3
        )
        
        # Update l1 based on the angle tracker
        l1.add_updater(lambda m: m.put_start_and_end_on(
            origin_point,
            origin_point + np.array([
                5 * np.cos(angle_tracker.get_value()),
                5 * np.sin(angle_tracker.get_value()),
                0
            ])
        ))
        
        self.add(l1)
        
        # Create the vertical line: (x, 0) to (x, 5)
        # Note: All coordinates are relative to origin_point
        v_line = always_redraw(lambda: Line(
            start=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())),
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * 5,
            color=WHITE,
            stroke_width=2
        ))
        
        # Create the horizontal line: (0, 5) to (x, 5)
        h_line = always_redraw(lambda: Line(
            start=origin_point + UP * 5,
            end=origin_point + RIGHT * (5 * np.cos(angle_tracker.get_value())) + UP * 5,
            color=WHITE,
            stroke_width=2
        ))
        
        self.add(v_line, h_line)
        
        # Animate the rotation clockwise (PI/2 -> 0)
        self.play(
            angle_tracker.animate.set_value(0),
            run_time=5,
            rate_func=linear
        )
        
        # Wait for a few seconds
        self.wait(2)
