from manim import *

class WallisProduct(Scene):
    def construct(self):
        # 创建公式，使用 \cdot 表示乘号
        # 用户要求的片段: 2/1·2/3·4/3·4/5·6/5
        formula = MathTex(
            r"\frac{2}{1} \cdot \frac{2}{3} \cdot \frac{4}{3} \cdot \frac{4}{5} \cdot \frac{6}{5}"
        )
        
        # 设置颜色为白色
        formula.set_color(WHITE)
        
        # 将公式添加到场景中心
        self.add(formula)
