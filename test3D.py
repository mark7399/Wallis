from manim import *

class ThreeDSceneExampleArrow(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()
        arrow = Arrow3D(start=ORIGIN, end=RIGHT * 3, color=GREEN)
        self.add_fixed_orientation_mobjects(arrow)
        self.add(axes)
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        self.begin_3dillusion_camera_rotation(rate=0.5)
        self.wait(3)
        self.stop_3dillusion_camera_rotation()