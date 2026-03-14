from manim import *

class PatternScene(Scene):
    def construct(self):
        # Recreate the end state of SequenceScene from 8.py
        
        # 1. Titles: (R^2 - x^2)^1, (R^2 - x^2)^2, (R^2 - x^2)^3
        # We need to position them exactly as they ended up in 8.py
        
        # Title 1: (R^2 - x^2)^1 at top left
        title1 = MathTex(r"(R^2 - x^2)^1", font_size=60)
        title1.to_edge(UP, buff=0.5).to_edge(LEFT, buff=1.0)
        
        # Title 2: (R^2 - x^2)^2 at top center (approx)
        # In 8.py, title2 was initially UP center. Then group2 (including title2) moved next to group1.
        # group1 width + buff. 
        # Let's just arrange them horizontally.
        title2 = MathTex(r"(R^2 - x^2)^2", font_size=60)
        
        # Title 3: (R^2 - x^2)^3 at top right
        title3 = MathTex(r"(R^2 - x^2)^3", font_size=60)
        title3.to_corner(UP + RIGHT, buff=1.0)
        
        # Arrange title2 between title1 and title3?
        # In 8.py logic: group2.next_to(group1, RIGHT, buff=1.0)
        # Let's approximate the layout or just set them up cleanly.
        # Since we are starting a new file/scene, we can just set them up directly.
        
        titles = VGroup(title1, title2, title3).arrange(RIGHT, buff=2.0)
        titles.to_edge(UP, buff=0.5)
        
        self.add(titles)
        
        # 2. Results
        # res1: 2/3
        # res2: 2x4 / 3x5
        # res3: 2x4x6 / 3x5x7
        
        # Position: Aligned with the "-" in the titles.
        # We need to find the x-coord of "-" in each title.
        
        # title1[0] is the whole expression string as VGroup of chars
        # ( R ^ 2 - x ^ 2 ) ^ 1
        # 0 1 2 3 4 5 6 7 8 9 10
        # Indices might vary slightly depending on spaces in LaTeX, but MathTex usually ignores spaces.
        # (R^2-x^2)^1 -> 11 chars?
        # Let's check index of "-"
        # title1 = MathTex(r"(R^2 - x^2)^1")
        # Let's just visually center them under the titles for now, then refine if needed.
        # User said "aligned with minus sign".
        
        # Let's use a helper to find the minus sign index or just approximate center of title.
        # The minus sign is roughly in the middle.
        
        # Let's try to get the minus sign x-coord directly if possible.
        # We'll assume index 4 (0-based) or search for it? 
        # No, let's just place them below the titles first.
        
        res1 = MathTex(r"\frac{2}{3}", color=YELLOW)
        res1.next_to(title1, DOWN, buff=2.0)
        
        res2 = MathTex(r"\frac{2 \times 4}{3 \times 5}", color=YELLOW)
        res2.next_to(title2, DOWN, buff=2.0)
        
        res3 = MathTex(r"\frac{2 \times 4 \times 6}{3 \times 5 \times 7}", color=YELLOW)
        res3.next_to(title3, DOWN, buff=2.0)
        
        # Align results with minus signs specifically
        # We can manually adjust x to match the visual center of the expression part "R^2 - x^2"
        # The minus is central to that.
        # Let's just use title.get_center()[0] for X for now, as the titles are roughly symmetric around -.
        # Refinement: The exponent ^1, ^2, ^3 shifts the center slightly right.
        # So we might want to shift results slightly left of title center?
        # Let's leave them centered under titles for this initial setup, usually looks okay.
        
        self.add(res1, res2, res3)
        self.wait(1)
        
        # 3. Animation: Base (R^2 - x^2) disappears, Exponent moves to "-" position
        
        # We need to separate the title into parts: Base, Exponent.
        # Title strings: "(R^2 - x^2)^1", "(R^2 - x^2)^2", "(R^2 - x^2)^3"
        # We want to remove "(R^2 - x^2)" and keep "^1", "^2", "^3"?
        # Or rather, user said "Base (R^2-x^2) disappears, exponent moves to original - position".
        # This implies the result should look like just the exponent floating where the minus was?
        # Or maybe the exponent replaces the minus?
        
        # Let's identify the parts.
        # Part 1: (R^2 - x^2)
        # Part 2: Exponent (1, 2, 3)
        # We need to access the exponent specifically.
        
        # Since we created titles as single MathTex strings, we can access submobjects.
        # But it's hard to know exact indices without trial.
        # Better strategy: Re-create titles composed of distinct MathTex objects.
        
        self.remove(titles)
        
        # New composed titles
        # Base: (R^2 - x^2)
        # Exp: 1, 2, 3
        # We also need to know where the "-" was.
        
        # Group 1
        base1 = MathTex(r"(R^2 - x^2)", font_size=60)
        exp1 = MathTex(r"1", font_size=60)
        # Layout: base1 then exp1 (superscript)
        # Manim's MathTex handles superscript positioning automatically if in one string.
        # If separate, we have to position manually.
        # title1_group = VGroup(base1, exp1).arrange(RIGHT, buff=0.1, aligned_edge=DOWN) 
        # Superscript is higher.
        # Let's just use the original titles and index slicing if we can, OR use substring matching.
        
        # Let's try creating them as:
        # t1 = MathTex("(R^2 - x^2)", "^1")
        # This allows accessing t1[0] (base) and t1[1] (exponent).
        # Note: MathTex arguments are concatenated.
        
        t1 = MathTex(r"(R^2 - x^2)", r"^1", font_size=60)
        t2 = MathTex(r"(R^2 - x^2)", r"^2", font_size=60)
        t3 = MathTex(r"(R^2 - x^2)", r"^3", font_size=60)
        
        # Arrange these new titles exactly where the old ones were
        new_titles = VGroup(t1, t2, t3).arrange(RIGHT, buff=2.0)
        new_titles.to_edge(UP, buff=0.5)
        
        # We need to ensure the visual layout matches "superscript"
        # MathTex(a, b) just puts them side by side. It doesn't automatically superscript b unless b starts with ^ and we trust LaTeX?
        # Actually MathTex concatenates strings then renders. So MathTex("A", "^2") renders "A^2".
        # So t1[0] is "R^2 - x^2" (with parens), t1[1] is "1" (the 1 from ^1).
        # Wait, does t1[1] include the caret? 
        # Manim VGroup for MathTex parts splits by the substrings provided.
        # So t1[0] corresponds to "(R^2 - x^2)"
        # t1[1] corresponds to "^1"
        
        self.add(new_titles)
        
        # We need to find the position of the "-" sign in the base.
        # base is t1[0].
        # We can try to find the "-" mobject within t1[0].
        # t1[0] is a VGroup of chars.
        # "(", "R", "^2", "-", "x", "^2", ")"
        # Indices approx: 0, 1..2, 3, 4, 5..6, 7
        # Let's assume the minus is the middle-ish element.
        # Let's assume we can find it by looking for the object with the horizontal line shape?
        # Or just hardcode index: 
        # ( R ^ 2 - x ^ 2 )
        # 0 1 2 3 4 5 6 7 8
        # The minus is likely index 4.
        
        minus1 = t1[0][4]
        minus2 = t2[0][4]
        minus3 = t3[0][4]
        
        # Target: Exponents (t1[1], t2[1], t3[1]) move to Minus positions.
        # But wait, t1[1] is "^1". We want just "1".
        # The "^" is usually not rendered as a visible character in MathTex if it's just indicating superscript.
        # But if we pass "^1" as a separate string, LaTeX renders it.
        # Does "^1" render as a superscript 1? Yes.
        # Does it include a visible caret? No.
        # So t1[1] IS the "1".
        
        # Animation:
        # 1. Fade out bases (t1[0], t2[0], t3[0]) EXCEPT the minus sign? 
        # User said: "Base (R^2-x^2) disappears".
        # "Index moves to original - position".
        # This implies the minus sign also disappears (part of base).
        # So we just need the coordinates of the minus sign before it disappears.
        
        # Target: Exponents (t1[1], t2[1], t3[1]) move to Minus vertical level, but aligned horizontally with results.
        target_pos1 = [res1.get_x(), minus1.get_y(), 0]
        target_pos2 = [res2.get_x(), minus2.get_y(), 0]
        target_pos3 = [res3.get_x(), minus3.get_y(), 0]
        
        # Scale up exponents? "Index magnified/enlarged" (指数放大)
        scale_factor = 1.5
        
        self.play(
            FadeOut(t1[0]), # Fade base
            FadeOut(t2[0]),
            FadeOut(t3[0]),
            
            t1[1].animate.move_to(target_pos1).scale(scale_factor),
            t2[1].animate.move_to(target_pos2).scale(scale_factor),
            t3[1].animate.move_to(target_pos3).scale(scale_factor),
            
            run_time=2
        )
        
        self.wait(3)

        # 4. Add exponent 0 column left of 1 column
        # Create new objects for exp 0 and result 1/1
        exp0 = MathTex(r"0", font_size=60).scale(scale_factor)
        res0 = MathTex(r"\frac{1}{1}", color=YELLOW)
        
        # Align exp0 vertically with other exponents (t1[1]), and res0 with other results
        # But we need to shift existing columns right first to make space.
        
        # Group existing columns
        col1 = VGroup(t1[1], res1)
        col2 = VGroup(t2[1], res2)
        col3 = VGroup(t3[1], res3)
        
        # Shift right
        shift_amount = 3.0 # Adjust based on screen space
        
        # Wait, we have 3 columns. Adding 2 more (0 and 1/2).
        # Total 5 columns. Screen width is ~14 units.
        # 14 / 5 = 2.8 width per column.
        # Current buff is 2.0.
        
        # Let's define a target arrangement.
        # We want 0, 1/2, 1, 2, 3 centered.
        # Let's calculate positions.
        
        self.play(
            col1.animate.shift(RIGHT * 2),
            col2.animate.shift(RIGHT * 2),
            col3.animate.shift(RIGHT * 2),
        )
        
        # Position col0
        # Relative to col1
        col0_group = VGroup(exp0, res0).arrange(DOWN, buff=2.0)
        # Align exp0 vertically with exp1 (t1[1])
        # Align res0 vertically with res1
        # Position col0 to the left of col1
        col0_group.next_to(col1, LEFT, buff=2.0)
        # Ensure vertical alignment matches exactly
        exp0.match_y(t1[1])
        res0.match_y(res1)
        col0_group.set_x(col1.get_x() - 3.0) # Manually set distance if needed
        
        self.play(FadeIn(col0_group))
        self.wait(1)
        
        # 5. Insert 1/2 column between 0 and 1
        # Create objects
        exp_half = MathTex(r"\frac{1}{2}", font_size=60).scale(scale_factor)
        res_half = MathTex(r"\square", color=YELLOW) # Box
        col_half_group = VGroup(exp_half, res_half).arrange(DOWN, buff=2.0)
        
        # Shift 1, 2, 3 more to the right? Or shift 0 to left?
        # Let's shift 1,2,3 right and 0 left to open space.
        
        self.play(
            col0_group.animate.shift(LEFT * 1.5),
            col1.animate.shift(RIGHT * 0.5),
            col2.animate.shift(RIGHT * 0.5),
            col3.animate.shift(RIGHT * 0.5),
        )
        
        # Position col_half between col0 and col1
        # Get midpoint
        mid_x = (col0_group.get_x() + col1.get_x()) / 2
        col_half_group.set_x(mid_x)
        exp_half.match_y(t1[1])
        res_half.match_y(res1)
        
        self.play(FadeIn(col_half_group))
        self.wait(3)
