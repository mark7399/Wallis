from manim import *
import numpy as np

class PolygonEvolution(ThreeDScene):
    def construct(self):
        # Configuration
        radius = 3
        color = WHITE
        
        # 1. Draw the Circle
        circle = Circle(radius=radius, color=color)
        self.add(circle)
        
        # Initial State: Triangle (n=3)
        # Fixed point at TOP (90 degrees = PI/2)
        # n=3: Top(90), then 90+120=210, 90+240=330.
        # 330 is in the 4th quadrant (Bottom Right).
        
        current_angles = [PI/2, PI/2 + 2*PI/3, PI/2 + 4*PI/3]
        
        # Shared variables for the updater
        self.transitioning = False
        self.start_angles_anim = current_angles
        self.end_angles_anim = current_angles
        
        t_tracker = ValueTracker(0)
        
        def get_point(angle):
            return radius * np.array([np.cos(angle), np.sin(angle), 0])

        def get_lines():
            g = VGroup()
            t = t_tracker.get_value()
            
            # Calculate points
            points = []
            # We interpolate between start and end lists
            # Note: During transition, len(start) == len(end) == n+1
            for i in range(len(self.start_angles_anim)):
                start = self.start_angles_anim[i]
                end = self.end_angles_anim[i]
                angle = interpolate(start, end, t)
                points.append(get_point(angle))
            
            if not points: return g
            
            # 1. Perimeter (0-1-2-...-last-0)
            perimeter = VGroup()
            # If transitioning, points includes the new point at the end
            # We want to draw the full perimeter of the current set of points
            points_loop = points + [points[0]]
            for i in range(len(points)):
                p1 = points_loop[i]
                p2 = points_loop[i+1]
                perimeter.add(Line(p1, p2, stroke_color=WHITE, stroke_width=2))
            g.add(perimeter)
            
            # 2. Moving Chords (Star from new point to ALL others)
            # The new point is the LAST point in the list (index -1)
            if self.transitioning:
                new_point = points[-1]
                # Connect to all other points (0 to n-2)
                # The perimeter handles connection to (n-2) and (0) ?
                # Perimeter connects (n-1) to (0) and (n-2) to (n-1).
                # So indices 0 and n-2 are neighbors.
                # We need chords to 1, 2, ... n-3.
                # But the user asked for "all points". Overdrawing is safer to ensure visibility.
                
                chords = VGroup()
                # Iterate over all existing points except the new one itself
                for i in range(len(points) - 1):
                    p_target = points[i]
                    # Draw line
                    chords.add(Line(new_point, p_target, stroke_color=WHITE, stroke_width=2))
                g.add(chords)
            
            return g

        # Use always_redraw to ensure clean reconstruction every frame
        lines = always_redraw(get_lines)
        self.add(lines)
        
        self.wait(1)
        
        # Loop n from 3 to 9 (transitioning to 4..10)
        for n in range(3, 20):
            # Prepare transition from n to n+1
            next_n = n + 1
            old_angles = self.start_angles_anim # Current state
            new_angles = []
            
            # Existing points 0 to n-1
            # Recalculate their positions for (n+1)-gon
            for k in range(n):
                angle = PI/2 + k * 2 * PI / next_n
                new_angles.append(angle)
            
            # The NEW point (index n)
            # Spawns at the Old Last Point's position (which is index n-1 of old_angles)
            spawn_angle = old_angles[-1] 
            # Moves to its position in the (n+1)-gon (index n)
            target_angle = PI/2 + n * 2 * PI / next_n
            
            # Update lists
            self.start_angles_anim = old_angles + [spawn_angle]
            self.end_angles_anim = new_angles + [target_angle]
            
            self.transitioning = True
            
            # Animate
            self.play(t_tracker.animate.set_value(1), run_time=2, rate_func=smooth)
            
            # Reset for next loop
            # The new state becomes the start state for the next step
            # Note: We must strip the "transition" flag and ensure lists match next n
            self.transitioning = False
            self.start_angles_anim = self.end_angles_anim
            t_tracker.set_value(0)
            self.wait(0.5)
