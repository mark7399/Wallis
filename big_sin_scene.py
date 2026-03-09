from manim import *

class BigSinScene(Scene):
    def construct(self):
        # Set background color to black
        self.camera.background_color = BLACK
        
        # Create a huge x=pi/2 text
        # Using MathTex for LaTeX rendering
        # Use \frac{\pi}{2} for a vertical fraction
        sin_text = MathTex(r"\pi").scale(19) # Adjust scale as needed to fill screen
        
        # Center it
        sin_text.move_to(ORIGIN)
        
        # Display it
        self.add(sin_text)
        self.wait(2)
