from manim import *

class SequenceScene(Scene):
    def construct(self):
        # 1. Initial Text
        title = MathTex("R^2 - x^2", font_size=60)
        title.move_to(ORIGIN)
        
        self.play(Write(title))
        self.wait(1)
        
        # 2. Move to top
        self.play(title.animate.to_edge(UP, buff=0.5))
        self.wait(0.5)
        
        # 3. List terms
        # We separate parts to manipulate them later
        # R^2, -, kd^2
        lines = VGroup()
        
        # Using separate strings for MathTex args to ensure separability
        # We need to make sure we can access R^2 (index 0), - (index 1), kd^2 (index 2)
        # For vdots, we just have index 0
        term_data = [
            ("R^2", "-", "0d^2"),
            ("R^2", "-", "1d^2"),
            ("R^2", "-", "4d^2"),
            ("R^2", "-", "9d^2"),
            (r"\vdots", "", ""), 
            ("R^2", "-", "R^2")
        ]
        
        for p1, p2, p3 in term_data:
            if p1 == r"\vdots":
                lines.add(MathTex(p1))
            else:
                lines.add(MathTex(p1, p2, p3))
            
        lines.arrange(DOWN, buff=0.3)
        lines.next_to(title, DOWN, buff=0.5)
        
        for line in lines:
            self.play(Write(line), run_time=0.5)
            
        self.wait(1)
        
        # 4. Brace (LEFT side)
        # User requested brace on the left: "{"
        brace = Brace(lines, direction=LEFT)
        brace_label = Text("项数为A", font_size=24).next_to(brace, LEFT)
        
        self.play(Create(brace), Write(brace_label))
        self.wait(2) 
        
        self.play(FadeOut(brace), FadeOut(brace_label))
        
        # 5. Summation Animation
        # Collect all R^2 (first submobject of each line except vdots)
        r2_group = VGroup()
        minus_group = VGroup()
        kd2_group = VGroup()
        others = VGroup() # vdots
        
        for line in lines:
            if len(line) == 3: # It's a term line
                r2_group.add(line[0])
                minus_group.add(line[1])
                kd2_group.add(line[2])
            else:
                others.add(line)
        
        # Target Equation parts: AR^2 - 1/3 AR^2
        # Target visual position: "In the position of R^2 - 4d^2" (roughly middle of list)
        target_center = lines[2].get_center()
        
        # Create the target expression components
        sum_term_1 = MathTex("A", "R^2", color=YELLOW)
        sum_minus = MathTex("-", color=YELLOW)
        sum_term_2 = MathTex(r"\frac{1}{3}", "A", "R^2", color=YELLOW)
        
        # Group them to arrange
        sum_eq = VGroup(sum_term_1, sum_minus, sum_term_2).arrange(RIGHT, buff=0.2)
        sum_eq.move_to(target_center)
        
        # Animation:
        # R^2s move to sum_term_1
        # minuses move to sum_minus
        # kd^2s move to sum_term_2
        # vdots fade out
        
        self.play(
            Transform(r2_group, sum_term_1),
            Transform(minus_group, sum_minus),
            Transform(kd2_group, sum_term_2),
            FadeOut(others),
            run_time=2
        )
        
        # 6. Title Update: (R^2 - x^2)^1
        new_title = MathTex(r"(R^2 - x^2)^1", font_size=60)
        new_title.move_to(title.get_center())
        
        self.play(Transform(title, new_title))
        self.wait(1)
        
        # 7. Full Result and Simplification
        # Form the full equation: AR^2 - 1/3 AR^2 = 2/3 AR^2
        
        full_eq = MathTex("A", "R^2", "-", r"\frac{1}{3}", "A", "R^2", "=", r"\frac{2}{3}", "A", "R^2", color=YELLOW)
        full_eq.move_to(sum_eq.get_center())
        
        # Swap the transformed groups with the actual full_eq object parts to make subsequent transforms easier
        self.remove(r2_group, minus_group, kd2_group) 
        self.add(full_eq[0:6]) # A R^2 - 1/3 A R^2
        
        # Animate appearing of "= 2/3 AR^2"
        self.play(Write(full_eq[6:]))
        self.wait(1)
        
        # Simplification: 1 - 1/3 = 2/3
        simple_eq = MathTex("1", "-", r"\frac{1}{3}", "=", r"\frac{2}{3}", color=YELLOW)
        simple_eq.move_to(full_eq.get_center())
        
        self.play(
            TransformMatchingTex(full_eq, simple_eq),
            run_time=2
        )
        
        self.wait(1)

        # 8. Move first group to left
        # Group title and simple_eq
        group1 = VGroup(title, simple_eq)
        
        # Move to LEFT edge with standard buffer
        self.play(group1.animate.to_edge(LEFT, buff=1.0))
        self.wait(1)
        
        # 9. Second Term (R^2 - x^2)^2
        title2 = MathTex(r"(R^2 - x^2)^2", font_size=60)
        title2.to_edge(UP, buff=0.5)
        # Center horizontally by default when moving to UP edge without other constraints,
        # but since scene camera hasn't moved, UP is top center.
        
        self.play(Write(title2))
        self.wait(0.5)
        
        # Expansion: R^4 - 2x^2R^2 + x^4
        # We need to separate parts for extraction
        expansion = MathTex(r"R^4", r"-2 x^2 R^2", r"+ x^4", font_size=48)
        expansion.next_to(title2, DOWN, buff=0.5)
        
        self.play(Write(expansion))
        self.wait(1)
        
        # 10. Coefficient Extraction Animation
        
        # Define template for perfect spacing
        # 1 - 2/3 + 1/5 = 8/15
        # Use separate strings to access parts, but let Manim layout them relative to each other
        template_n2 = MathTex("1", r"- \frac{2}{3}", r"+ \frac{1}{5}", r"= \frac{8}{15}", color=YELLOW)
        
        # Set y to match simple_eq
        target_y = simple_eq.get_y()
        
        # We want the template to be somewhat centered in the remaining space or aligned with expansion?
        # Let's center it under expansion first, then use its parts' positions.
        template_n2.next_to(expansion, DOWN, buff=1.5)
        # Override Y to match target_y exactly
        template_n2.set_y(target_y)
        
        # Don't add template_n2 to scene yet, we just use its positions
        
        # Term 1: R^4 -> 1
        c1 = MathTex("1", color=YELLOW)
        # Start at expansion[0] x, but target_y
        c1.move_to([expansion[0].get_x(), target_y, 0])
        
        self.play(TransformFromCopy(expansion[0], c1))
        
        # Term 2: -2 x^2 R^2 -> -2/3
        # Steps: -2 * 1/(2+1) -> -2/3
        
        # Intermediate 1: -2 * 1/(2+1)
        term2_step1 = MathTex(r"-2 \times \frac{1}{2+1}", color=YELLOW)
        # Position initially next to c1? Or just under expansion[1]?
        # Let's position under expansion[1] for calculation, then move to template position
        term2_step1.move_to([expansion[1].get_x(), target_y, 0])
        
        self.play(TransformFromCopy(expansion[1], term2_step1)) 
        self.wait(0.5)
        
        term2_step2 = MathTex(r"-2 \times \frac{1}{3}", color=YELLOW)
        term2_step2.move_to(term2_step1)
        
        self.play(ReplacementTransform(term2_step1, term2_step2))
        self.wait(0.5)
        
        term2_final = MathTex(r"- \frac{2}{3}", color=YELLOW)
        term2_final.move_to(term2_step2)
        
        self.play(ReplacementTransform(term2_step2, term2_final)) 
        c2 = term2_final 
        
        # Move c2 next to c1 (using template position)
        # We want c1 and c2 to move to their final positions defined by template_n2
        # Wait, c1 is currently at [expansion[0].x, y]. template_n2[0] might be elsewhere.
        # Let's move c1 to template_n2[0] and c2 to template_n2[1] simultaneously?
        # Or just move c2 to template_n2[1] assuming c1 is close enough?
        # Let's animate both to be safe and clean.
        
        self.play(
            c1.animate.move_to(template_n2[0]),
            c2.animate.move_to(template_n2[1])
        )
        
        # Term 3: x^4 -> 1/5
        # expansion[2] is "+ x^4"
        
        # Intermediate: + 1/(4+1)
        term3_step1 = MathTex(r"+ \frac{1}{4+1}", color=YELLOW)
        term3_step1.move_to([expansion[2].get_x(), target_y, 0])
        
        self.play(TransformFromCopy(expansion[2], term3_step1))
        self.wait(0.5)
        
        term3_final = MathTex(r"+ \frac{1}{5}", color=YELLOW)
        term3_final.move_to(term3_step1)
        
        self.play(ReplacementTransform(term3_step1, term3_final))
        c3 = term3_final
        
        # Move c3 to template_n2[2]
        self.play(c3.animate.move_to(template_n2[2]))
        
        # Result: = 8/15
        res = MathTex(r"= \frac{8}{15}", color=YELLOW)
        res.move_to(template_n2[3])
        
        self.play(Write(res))
        self.wait(2)

        # 11. Prepare for n=3
        # Group n=2 elements
        group2 = VGroup(title2, expansion, c1, c2, c3, res)
        
        # Move group2 to left, next to group1
        # Let's see where group1 is.
        # group1.get_right()
        self.play(group2.animate.next_to(group1, RIGHT, buff=1.0))
        self.wait(1)
        
        # 12. Third Term (R^2 - x^2)^3
        title3 = MathTex(r"(R^2 - x^2)^3", font_size=60)
        # Position in the top right corner
        # Use to_corner(UP + RIGHT) or manual positioning
        title3.to_corner(UP + RIGHT, buff=1.0)
        # Or align with previous title's Y but X is towards the right edge
        title3.to_edge(UP, buff=0.5).to_edge(RIGHT, buff=1.0)
        
        self.play(Write(title3))
        self.wait(0.5)
        
        # Expansion: R^6 - 3 R^4 x^2 + 3 R^2 x^4 - x^6
        expansion3 = MathTex(r"R^6", r"-3 R^4 x^2", r"+ 3 R^2 x^4", r"- x^6", font_size=40)
        expansion3.next_to(title3, DOWN, buff=0.5)
        # Ensure it stays within screen bounds on the right
        if expansion3.get_right()[0] > config.frame_x_radius - 0.5:
            expansion3.to_edge(RIGHT, buff=0.5)
        
        self.play(Write(expansion3))
        self.wait(1)
        
        # Template for n=3 result: 1 - 1 + 3/5 - 1/7 = 16/35
        template_n3 = MathTex("1", "- 1", r"+ \frac{3}{5}", r"- \frac{1}{7}", r"= \frac{16}{35}", color=YELLOW)
        
        # Position template:
        # Vertically aligned with other results (target_y)
        # Horizontally aligned somewhat with expansion3 or just right side
        template_n3.next_to(expansion3, DOWN, buff=1.5)
        template_n3.set_y(target_y) # Enforce same height
        # Also check right bound
        if template_n3.get_right()[0] > config.frame_x_radius - 0.5:
            template_n3.to_edge(RIGHT, buff=0.5)
            # Re-enforce Y
            template_n3.set_y(target_y)
        
        # Extraction n=3
        
        # 1. R^6 -> 1
        d1 = MathTex("1", color=YELLOW)
        d1.move_to([expansion3[0].get_x(), target_y, 0])
        self.play(TransformFromCopy(expansion3[0], d1))
        
        # 2. -3 R^4 x^2 -> -3 * 1/3 = -1
        d2_step1 = MathTex(r"-3 \times \frac{1}{3}", color=YELLOW)
        d2_step1.move_to([expansion3[1].get_x(), target_y, 0])
        self.play(TransformFromCopy(expansion3[1], d2_step1))
        self.wait(0.5)
        
        d2_final = MathTex("- 1", color=YELLOW)
        d2_final.move_to(d2_step1)
        self.play(ReplacementTransform(d2_step1, d2_final))
        d2 = d2_final
        
        # Move to template
        self.play(
            d1.animate.move_to(template_n3[0]),
            d2.animate.move_to(template_n3[1])
        )
        
        # 3. +3 R^2 x^4 -> +3 * 1/5 = 3/5
        d3_step1 = MathTex(r"+ 3 \times \frac{1}{5}", color=YELLOW)
        d3_step1.move_to([expansion3[2].get_x(), target_y, 0])
        self.play(TransformFromCopy(expansion3[2], d3_step1))
        self.wait(0.5)
        
        d3_final = MathTex(r"+ \frac{3}{5}", color=YELLOW)
        d3_final.move_to(d3_step1)
        self.play(ReplacementTransform(d3_step1, d3_final))
        d3 = d3_final
        
        # Move to template
        self.play(d3.animate.move_to(template_n3[2]))
        
        # 4. - x^6 -> - 1/7
        d4_step1 = MathTex(r"- \frac{1}{7}", color=YELLOW) # Direct, simpler step for last term?
        # Or show step? - 1/(6+1)
        d4_step1 = MathTex(r"- \frac{1}{6+1}", color=YELLOW)
        d4_step1.move_to([expansion3[3].get_x(), target_y, 0])
        self.play(TransformFromCopy(expansion3[3], d4_step1))
        self.wait(0.5)
        
        d4_final = MathTex(r"- \frac{1}{7}", color=YELLOW)
        d4_final.move_to(d4_step1)
        self.play(ReplacementTransform(d4_step1, d4_final))
        d4 = d4_final
        
        # Move to template
        self.play(d4.animate.move_to(template_n3[3]))
        
        # Result
        res3 = MathTex(r"= \frac{16}{35}", color=YELLOW)
        res3.move_to(template_n3[4])
        self.play(Write(res3))
        
        self.wait(3)

        # 13. Simplification & Pattern Finding
        
        # Step 1: 1 -> 1/1 in all 3 equations
        
        # simple_eq: 1 - 1/3 = 2/3
        # c1: 1
        # d1: 1
        
        # simple_eq[0] is "1"
        new_simple_1 = MathTex(r"\frac{1}{1}", color=YELLOW).move_to(simple_eq[0])
        new_c1 = MathTex(r"\frac{1}{1}", color=YELLOW).move_to(c1)
        new_d1 = MathTex(r"\frac{1}{1}", color=YELLOW).move_to(d1)
        
        self.play(
            Transform(simple_eq[0], new_simple_1),
            Transform(c1, new_c1),
            Transform(d1, new_d1)
        )
        self.wait(1)
        
        # Step 2: In eq 3, -1 -> -3/3
        # d2 is "- 1" (or similar object)
        # We want to replace "- 1" with "- 3/3"
        new_d2 = MathTex(r"- \frac{3}{3}", color=YELLOW).move_to(d2)
        self.play(ReplacementTransform(d2, new_d2))
        d2 = new_d2 # Update reference
        self.wait(1)
        
        # Step 3: In eq 3, 16/35 -> 48/105
        # res3 is "= 16/35"
        new_res3 = MathTex(r"= \frac{48}{105}", color=YELLOW).move_to(res3)
        self.play(ReplacementTransform(res3, new_res3))
        res3 = new_res3
        self.wait(1)

        # Cleanup intermediate terms, keep only results
        # Eq 1: simple_eq is "1 - 1/3 = 2/3" (now "1/1 - 1/3 = 2/3")
        # We want to keep "2/3" (part of simple_eq or separate object?)
        # simple_eq has parts. Let's create new isolated result objects and fade out the rest.
        
        # Eq 1 Result: 2/3
        # Position: Align with "-" in title (R^2 - x^2)^1
        # title is (R^2 - x^2)^1. The minus is roughly center.
        # Let's find the x-coord of the minus sign in title.
        # title[0] is "(R^2-x^2)^1". MathTex parses as one mobject usually unless substrings provided.
        # But we created title with one string. We can approximate or use sub-mobjects if Manim parsed them.
        # Manim's MathTex usually breaks down by symbols.
        # Let's guess index or use visual alignment.
        # title was created as MathTex(r"(R^2 - x^2)^1").
        # Minus sign is index 3 likely: (, R, ^2, -, ...
        # Let's try to get the minus sign.
        
        # title structure:
        # 0: (
        # 1: R
        # 2: ^2
        # 3: -
        # ...
        target_x1 = title[0][3].get_x()
        
        # Create final result object 2/3
        final_res1 = MathTex(r"\frac{2}{3}", color=YELLOW)
        final_res1.set_x(target_x1)
        final_res1.set_y(simple_eq.get_y())
        
        # Eq 2 Result: 8/15
        # title2: (R^2 - x^2)^2
        target_x2 = title2[0][3].get_x()
        final_res2 = MathTex(r"\frac{8}{15}", color=YELLOW)
        final_res2.set_x(target_x2)
        final_res2.set_y(res.get_y())
        
        # Eq 3 Result: 48/105
        # title3: (R^2 - x^2)^3
        target_x3 = title3[0][3].get_x()
        final_res3 = MathTex(r"\frac{48}{105}", color=YELLOW)
        final_res3.set_x(target_x3)
        final_res3.set_y(res3.get_y())
        
        # Animate transformation
        # Fade out everything except the results, and move results to new positions
        # Or transform current results to new positions and fade others
        
        # Current objects to fade out:
        # Eq 1: simple_eq parts except the result part.
        # simple_eq was "1 - 1/3 = 2/3". 
        # It has 5 parts: 1, -, 1/3, =, 2/3.
        # We want to fade simple_eq[0:4] and transform simple_eq[4] to final_res1
        
        # Eq 2: template_n2 was used but c1, c2, c3, res are on screen.
        # c1(1), c2(-2/3), c3(1/5), res(= 8/15).
        # Fade c1, c2, c3, res[0] (=). Transform res[1:] (8/15) to final_res2.
        
        # Eq 3: template_n3 used. d1, d2, d3, d4, res3(= 48/105).
        # Fade d1, d2, d3, d4, res3[0]. Transform res3[1:] to final_res3.
        
        self.play(
            FadeOut(simple_eq[0:4]),
            Transform(simple_eq[4], final_res1),
            
            FadeOut(c1), FadeOut(c2), FadeOut(c3), FadeOut(res[0]), # res is "= 8/15" (single obj or split?)
            # Wait, res was created as MathTex(r"= \frac{8}{15}") which is usually ONE mobject if no spaces/separators
            # If it's one mobject, res[0] is the whole thing or first char?
            # MathTex with one string creates a VGroup containing the characters.
            # So res[0] is '='. res[1:] are the rest.
            # BUT if we want to transform the fraction part, we should be careful.
            # Let's just fade out res entirely and FadeIn final_res2?
            # Or Transform res to final_res2.
            # User asked to "keep only 2/3, 8/15, 48/105".
            # final_res2 is "8/15". res was "= 8/15".
            # So we want to transform "8/15" part of res to final_res2?
            # Or just transform the whole res to final_res2?
            # Let's transform the whole res to final_res2.
            Transform(res, final_res2),
            
            FadeOut(d1), FadeOut(d2), FadeOut(d3), FadeOut(d4), 
            Transform(res3, final_res3)
        )
        
        # Update references for next steps
        # res now looks like final_res2 ("8/15")
        # res3 now looks like final_res3 ("48/105")
        
        # Step 4: Factor denominators
        # Eq 2: 8/15 -> 8 / (3*5)
        # res (the object that was 8/15)
        # We need to transform it.
        new_res_factored = MathTex(r"\frac{8}{3 \times 5}", color=YELLOW).move_to(res) # Using the object we transformed to
        self.play(Transform(res, new_res_factored))
        
        # Eq 3: 48/105 -> 48 / (3*5*7)
        new_res3_factored = MathTex(r"\frac{48}{3 \times 5 \times 7}", color=YELLOW).move_to(res3)
        self.play(Transform(res3, new_res3_factored))
        
        self.wait(1)

        # Step 5: Factor numerators
        # Eq 2: 8 -> 2x4
        # res is now 8 / (3x5)
        new_res_num_factored = MathTex(r"\frac{2 \times 4}{3 \times 5}", color=YELLOW).move_to(res)
        self.play(Transform(res, new_res_num_factored))
        
        # Eq 3: 48 -> 2x4x6
        # res3 is now 48 / (3x5x7)
        new_res3_num_factored = MathTex(r"\frac{2 \times 4 \times 6}{3 \times 5 \times 7}", color=YELLOW).move_to(res3)
        self.play(Transform(res3, new_res3_num_factored))
        
        self.wait(3)
