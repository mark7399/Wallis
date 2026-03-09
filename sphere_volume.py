from manim import *
import numpy as np

class SphereVolume(ThreeDScene):
    def construct(self):
        # Configuration
        d = 0.25
        R = 3
        # In Manim, coordinates are usually centered. 
        # We will set the origin at LEFT * 4 to give space, 
        # or just keep it centered and move the camera.
        # Let's keep ORIGIN as (0,0,0) for simplicity of rotation logic.
        
        # 1. Setup Scene: XY plane, no axes/grid (implicit by not adding them)
        # Origin labeled 0d, right to 12d
        
        labels = VGroup()
        # 0d to 12d means 0*d, 1*d, ..., 12*d.
        # 12*d = 3 = R.
        for i in range(13): # 0 to 12
            label_text = Text(f"{i}d", font_size=20)
            # Position: x = i * d
            # We shift slightly down
            label_text.move_to(RIGHT * (i * d) + DOWN * 0.3)
            labels.add(label_text)
            
        self.play(Write(labels))
        
        # 2. Top Text: sqrt(R^2 - x^2)
        # Fixed in frame
        formula_1 = MathTex(r"\sqrt{R^2 - x^2}", font_size=36)
        formula_1.to_edge(UP)
        self.add_fixed_in_frame_mobjects(formula_1)
        self.play(Write(formula_1))
        
        # 3. Rectangles
        # "Green to Yellow gradient"
        # "Height for every d... initial R, final 0"
        # We create 12 rectangles for intervals [0, d), [d, 2d)... [11d, 12d)
        rects = VGroup()
        cylinders = VGroup() # Pre-create for later
        
        # Color gradient logic
        colors = color_gradient([GREEN, YELLOW], 12)
        
        for i in range(12):
            x_start = i * d
            # Height based on left endpoint or midpoint?
            # Standard Riemann sum often uses left or mid. 
            # Prompt: "Initial height R". At x=0, sqrt(R^2-0) = R. 
            # So left endpoint matches "Initial height R".
            height = np.sqrt(R**2 - x_start**2)
            
            # Create Rectangle
            # Width d, Height height
            rect = Rectangle(width=d, height=height)
            rect.set_stroke(width=1)
            rect.set_fill(colors[i], opacity=0.6)
            
            # Position: 
            # Center X = x_start + d/2
            # Center Y = height / 2 (since it sits on axis)
            rect.move_to(RIGHT * (x_start + d/2) + UP * (height / 2))
            
            rects.add(rect)
            
            # Create corresponding Cylinder (Disk) for later
            # Cylinder in Manim is vertical by default? 
            # Cylinder(radius, height).
            # We want a disk with thickness 'd' and radius 'height'.
            # The disk should lie along the X axis.
            # Manim Cylinder is along Z axis usually? Or Y?
            # Cylinder axis is usually the line connecting start and end.
            # We want it from x_start to x_end along X axis.
            
            # Cylinder creates a tube.
            cyl = Cylinder(radius=height, height=d, direction=RIGHT)
            cyl.set_fill(colors[i], opacity=0.6) # Match rect color?
            # Cylinder center needs to be at (x_start + d/2, 0, 0)
            cyl.move_to(RIGHT * (x_start + d/2))
            # Manim Cylinder might be hollow or solid. By default solid.
            cylinders.add(cyl)

        # Animation: Show rectangles
        # "Display as a line" -> Maybe GrowFromEdge?
        self.play(LaggedStart(*[GrowFromEdge(r, DOWN) for r in rects], lag_ratio=0.1))
        
        # 4. Change Text to R^2 - x^2
        formula_2 = MathTex(r"R^2 - x^2", font_size=36)
        formula_2.to_edge(UP)
        
        self.play(Transform(formula_1, formula_2))
        # Ensure it stays fixed
        self.remove(formula_1)
        self.add_fixed_in_frame_mobjects(formula_2)
        
        # 5. Camera Move
        # "Centered at origin, left turn 30 degrees"
        # Default phi=0, theta=-90 (facing XY plane).
        # We want to see 3D.
        # "Left turn 30 degrees" usually means rotating the camera around Z or changing theta.
        # Let's go to a standard 3D view first or just rotate?
        # "Camera centered at origin, left turn 30 degrees".
        # Assuming we start from 2D view (phi=0).
        # We likely want some phi to see the 3D structure (volume).
        # If we stay at phi=0, we can't see the rotation around X axis well (it will look like a line).
        # So I assume we move to a 3D perspective.
        # Let's try phi=75 degrees, theta = -90 + 30 ? Or just -30?
        # Let's assume standard view (phi=75, theta=-45) then rotate left 30?
        # Or maybe the user implies just theta rotation?
        # Let's set a nice 3D angle.
        
        self.move_camera(phi=70 * DEGREES, theta=(-90 + 30) * DEGREES, run_time=2)
        
        # 6. Gear-like Rotation
        # "From origin to end order... gear like... first turns... second starts..."
        # "Leaves painted volume"
        
        # We will rotate the rects 360 degrees (2*PI) around the X-axis (RIGHT).
        # At the same time, we FadeIn the cylinder to represent the volume.
        
        gear_anims = []
        for i in range(12):
            rect = rects[i]
            cyl = cylinders[i]
            
            # Rotation animation
            # Rotate about the X-axis. 
            # axis=RIGHT.
            # about_point: Center of the rect's base on the axis?
            # Rect center is (x_mid, h/2, 0).
            # We want to rotate around the line y=0, z=0.
            # So about_point should be (x_mid, 0, 0).
            x_mid = i*d + d/2
            rot_anim = Rotate(rect, angle=2*PI, axis=RIGHT, about_point=np.array([x_mid, 0, 0]))
            
            # Volume appearance
            # We want it to look like the rect is sweeping it.
            # Simple FadeIn is okay, but maybe Create is better?
            # Let's stick to FadeIn for volume solidity.
            vol_anim = FadeIn(cyl)
            
            # Combine
            gear_anims.append(AnimationGroup(rot_anim, vol_anim))
            
        # Execute with lag
        # "First turns a bit, second starts..."
        self.play(LaggedStart(*gear_anims, lag_ratio=0.3, run_time=6))
        
        self.wait(2)
