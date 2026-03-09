from manim import *

class MultiplicationScene(Scene):
    def construct(self):
        # 创建大号橙色字体 "3 x 5"
        equation = MathTex("3", "\\times", "5").scale(3).set_color(ORANGE)
        
        # 创建大号橙色字体 "15"
        result = MathTex("15").scale(3).set_color(ORANGE)
        
        # 居中显示 (默认就是居中，但显式调用确保无误)
        equation.move_to(ORIGIN)
        result.move_to(ORIGIN)
        
        # 动画流程：
        # 1. 显示 "3 x 5" (1秒)
        self.play(Write(equation), run_time=1)
        
        # 2. 停顿 (1秒)
        self.wait(1)
        
        # 3. 变换为 "15" (1秒)
        self.play(ReplacementTransform(equation, result), run_time=1)
        
        # 4. 停顿 (1秒) - 总共4秒
        self.wait(1)
