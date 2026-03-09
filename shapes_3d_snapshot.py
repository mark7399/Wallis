from manim import *

class Shapes3DSnapshot(ThreeDScene):
    def construct(self):
        # Setting background color
        self.camera.background_color = "#16161d"
        
        # Style configuration
        stroke_width = 2
        color = WHITE
        
        # ---------------------------------------------------------
        # 1. Triangle
        # ---------------------------------------------------------
        p1 = [-1.2, -1, 0]
        p2 = [1.2, -1, 0]
        p3 = [0.2, 1.2, 0]
        triangle = Polygon(p1, p2, p3, color=color, stroke_width=stroke_width)
        triangle.shift(LEFT * 4)
        
        # Annotations
        tri_top = np.array([-3.8, 1.2, 0])
        tri_foot = np.array([-3.8, -1, 0])
        tri_h_line = DashedLine(tri_top, tri_foot, color=YELLOW, stroke_width=2)
        tri_h_label = MathTex("h").next_to(tri_h_line, RIGHT, buff=0.1).scale(0.8)
        
        tri_base_center = np.array([-4.0, -1, 0])
        tri_d_label = MathTex("d").move_to(tri_base_center + DOWN * 0.4).scale(0.8)
        
        # Formula & Coefficient
        y_level = 2.5
        tri_formula = MathTex("h", "\\cdot", "d").move_to(LEFT * 4 + UP * y_level)
        coeff_tri = MathTex("{1 \\over 2}", color=YELLOW).next_to(tri_formula, LEFT, buff=0.1)
        
        # ---------------------------------------------------------
        # 2. Circle
        # ---------------------------------------------------------
        circle = Circle(radius=1.5, color=color, stroke_width=stroke_width)
        circle.shift(ORIGIN)
        
        # Annotations
        circ_r_line = Line(ORIGIN, np.array([1.5, 0, 0]), color=YELLOW, stroke_width=2)
        circ_r_label = MathTex("r").next_to(circ_r_line, UP, buff=0.1).scale(0.8)
        
        # Formula & Coefficient
        circ_formula = MathTex("r", "^2").move_to(ORIGIN + UP * y_level)
        coeff_circ = MathTex("\\pi", color=YELLOW).next_to(circ_formula, LEFT, buff=0.1)
        coeff_circ.match_y(circ_formula[0])
        
        # ---------------------------------------------------------
        # 3. Tetrahedron
        # ---------------------------------------------------------
        # Definition
        v_top = np.array([0, 1.5, 0])
        v1 = np.array([-1, -1, 1])
        v2 = np.array([1, -1, 0.5])
        v3 = np.array([0, -1, -1.2])
        vertices = [v_top, v1, v2, v3]
        
        pyramid_structure_group = VGroup()
        tet_lines_group = VGroup()
        pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (3, 1)]
        for i, j in pairs:
            line = Line(vertices[i], vertices[j], color=color, stroke_width=stroke_width)
            tet_lines_group.add(line)
        pyramid_structure_group.add(tet_lines_group)
        
        local_base_center = (v1 + v2 + v3) / 3
        tet_h_line_raw = DashedLine(v_top, local_base_center, color=YELLOW, stroke_width=2)
        pyramid_structure_group.add(tet_h_line_raw)
        
        # Transformations (Shift then Rotate)
        pyramid_structure_group.shift(RIGHT * 4)
        pyramid_structure_group.rotate(20 * DEGREES, axis=UP)
        pyramid_structure_group.rotate(10 * DEGREES, axis=RIGHT)
        
        # Extract transformed parts for referencing position
        tet_h_line = pyramid_structure_group[1]
        
        # Annotations
        tet_h_label = MathTex("h").next_to(tet_h_line, RIGHT, buff=0.1).scale(0.8)
        tet_base_center_world = tet_h_line.get_end()
        tet_S_label = MathTex("S").move_to(tet_base_center_world + DOWN*0.5 + RIGHT*0.5).scale(0.8)
        
        # Formula & Coefficient
        tet_formula = MathTex("S", "\\cdot", "h").move_to(RIGHT * 4 + UP * y_level)
        coeff_tet = MathTex("{1 \\over 3}", color=YELLOW).next_to(tet_formula, LEFT, buff=0.1)
        
        # ---------------------------------------------------------
        # ADD EVERYTHING
        # ---------------------------------------------------------
        
        # Grouping
        tri_group = VGroup(
            triangle, tri_h_line, tri_h_label, tri_d_label,
            tri_formula, coeff_tri
        )
        
        circ_group = VGroup(
            circle, circ_r_line, circ_r_label,
            circ_formula, coeff_circ
        )
        
        tet_group = VGroup(
            pyramid_structure_group, tet_h_label, tet_S_label,
            tet_formula, coeff_tet
        )
        
        self.add(tri_group, circ_group, tet_group)
        self.wait(1)
        
        # ---------------------------------------------------------
        # NEW ANIMATION: Pan to Triangle
        # ---------------------------------------------------------
        # Move Triangle to Center (from Left*4 to Origin -> Shift Right*4)
        # Simultaneously fade out others (and shift them right to maintain relative position during fade)
        
        self.play(
            tri_group.animate.shift(RIGHT * 4),
            FadeOut(circ_group, shift=RIGHT * 4),
            FadeOut(tet_group, shift=RIGHT * 4),
            run_time=2
        )
        
        # ---------------------------------------------------------
        # NEW: Triangle Area Proof Animation
        # ---------------------------------------------------------
        
        # 1. Formula -> S_triangle, Remove h/d labels
        s_tri_tex = MathTex("S_\\triangle").move_to(tri_formula.get_center()).shift(RIGHT * 4) # Shifted because group moved
        # Adjust position to be where formula ends up
        # tri_formula was at LEFT*4 + UP*2.5. After shift RIGHT*4, it is at UP*2.5.
        s_tri_tex.move_to(UP * 2.5)
        
        self.play(
            FadeOut(tri_h_line),
            FadeOut(tri_h_label),
            FadeOut(tri_d_label),
            FadeOut(coeff_tri),
            Transform(tri_formula, s_tri_tex),
            run_time=1.5
        )
        
        # 2. Duplicate and Rotate Triangle
        # Vertices of triangle (now centered):
        # Original: p1[-1.2, -1], p2[1.2, -1], p3[0.2, 1.2]
        # Shifted RIGHT*4: p1[2.8, -1], p2[5.2, -1], p3[4.2, 1.2] -- Wait!
        # The triangle was at LEFT*4 originally.
        # Shift RIGHT*4 brings it to ORIGIN.
        # So coords are: p1[-1.2, -1], p2[1.2, -1], p3[0.2, 1.2]
        
        p1 = np.array([-1.2, -1, 0])
        p2 = np.array([1.2, -1, 0])
        p3 = np.array([0.2, 1.2, 0])
        
        # Right edge is p2-p3
        midpoint = (p2 + p3) / 2
        
        tri_copy = triangle.copy()
        tri_copy.set_color(WHITE) # Ensure consistent color
        
        # Formula: 2 S_triangle (Yellow 2, White S_triangle)
        two_s_tri = MathTex("2", "S_\\triangle").move_to(s_tri_tex)
        two_s_tri[0].set_color(YELLOW) # "2"
        two_s_tri[1].set_color(WHITE) # "S_triangle"
        
        self.play(
            Rotate(tri_copy, angle=PI, about_point=midpoint),
            Transform(tri_formula, two_s_tri),
            run_time=2
        )
        
        # 3. Cut and Paste -> Rectangle
        # Current shape: Parallelogram formed by triangle + tri_copy
        # We need to cut the right overhang and move to left.
        # The right overhang is the triangle part of tri_copy to the right of x=1.2 (p2.x)
        
        # Define the cut pieces visually to replace the current triangles
        # Left Trapezoid (Main body): p1, p2, (1.2, 1.2), p3
        # Right Triangle (Cut piece): p2, (2.6, 1.2), (1.2, 1.2) -> where 2.6 is p1 rotated
        
        # Verify rotated p1: 2*midpoint - p1
        # midpoint = (1.2+0.2)/2, (-1+1.2)/2 = (0.7, 0.1)
        # rotated_p1 = 2*(0.7, 0.1) - (-1.2, -1) = (1.4, 0.2) - (-1.2, -1) = (2.6, 1.2). Correct.
        
        # Vertices for polygons
        v_p1 = [-1.2, -1, 0]
        v_p2 = [1.2, -1, 0]
        v_p3 = [0.2, 1.2, 0]
        v_p4 = [2.6, 1.2, 0] # Rotated p1
        v_cut_top = [1.2, 1.2, 0] # Point on top edge above p2
        
        trapezoid = Polygon(v_p1, v_p2, v_cut_top, v_p3, color=WHITE, stroke_width=2)
        cut_triangle = Polygon(v_p2, v_p4, v_cut_top, color=WHITE, stroke_width=2)
        
        # Group to replace existing
        parallelogram_group = VGroup(trapezoid, cut_triangle)
        
        self.add(parallelogram_group)
        self.remove(triangle, tri_copy)
        
        # Move cut_triangle to left: Vector is (-2.4, 0, 0)
        # Formula: 2 S_triangle = d . h
        # d label at bottom, h label at side
        
        # New formula
        rect_formula = MathTex("2", "S_\\triangle", "=", "d", "\\cdot", "h")
        rect_formula[0].set_color(YELLOW) # "2"
        rect_formula[1:].set_color(WHITE) # Rest white
        rect_formula.move_to(two_s_tri)
        
        # Labels for Rectangle
        # Rectangle will be from x=-1.2 to 1.2
        rect_d_label = MathTex("d").move_to(DOWN * 1.4) # Below base
        rect_h_label = MathTex("h").move_to(RIGHT * 1.4 + UP * 0.1) # Right side
        
        self.play(
            cut_triangle.animate.shift(LEFT * 2.4),
            Transform(tri_formula, rect_formula),
            FadeIn(rect_d_label),
            FadeIn(rect_h_label),
            run_time=2
        )
        
        # 4. Derivation and Rewind
        # Formula: 2 S = d h  ->  S = 1/2 d h
        # Geometry: Rectangle -> Original Triangle
        
        # Target formula
        final_formula = MathTex("S_\\triangle", "=", "{1 \\over 2}", "d", "\\cdot", "h")
        final_formula[2].set_color(YELLOW) # "1/2"
        final_formula[0].set_color(WHITE)
        final_formula[1].set_color(WHITE)
        final_formula[3:].set_color(WHITE)
        final_formula.move_to(rect_formula)
        
        # Align parts for transform
        # "2" (index 0) -> "1/2" (index 2)
        # "S" (index 1) -> "S" (index 0)
        # "=" (index 2) -> "=" (index 1)
        # "d" (index 3) -> "d" (index 3)
        # "." (index 4) -> "." (index 4)
        # "h" (index 5) -> "h" (index 5)
        
        # We need to group geometry to animate back
        # The cut_triangle is now at left.
        # Reverse: cut_triangle moves RIGHT 2.4.
        # Then we switch back to triangle+copy and rotate copy back?
        # Or just Transform(parallelogram_group, triangle) to morph it directly.
        # User said "倒放回原来的三角形" (Rewind back to original triangle).
        # A direct Transform to 'triangle' might look like shrinking/morphing.
        # A better rewind is to reverse the cut move, then fade out the extra parts.
        
        # Let's try to animate the cut piece back and fade out extra stuff
        # while transforming the formula.
        
        # Re-create original triangle object for final state
        triangle_final = Polygon(v_p1, v_p2, v_p3, color=WHITE, stroke_width=2)
        
        self.play(
            # Formula Change
            TransformMatchingTex(tri_formula, final_formula, key_map={"2": "{1 \\over 2}"}),
            
            # Geometry Rewind
            # 1. Move cut piece back
            cut_triangle.animate.shift(RIGHT * 2.4),
            # 2. Transform back to original triangle
            ReplacementTransform(parallelogram_group, triangle_final),
            
            # Remove rectangle labels
            FadeOut(rect_d_label),
            FadeOut(rect_h_label),
            
            run_time=2.5
        )
        
        self.wait(2)
        


        
        # ---------------------------------------------------------
        # NEW: Reset Scene and Pan to Tetrahedron
        # ---------------------------------------------------------
        
        # 1. Clear Current Scene (Triangle and its formula)
        self.play(
            FadeOut(triangle_final),
            FadeOut(final_formula), # Corrected variable name to fade out the last visible formula
            run_time=1
        )
        
        # 2. Restore Initial Scene (All 3 shapes at original positions)
        # We need to recreate them because we faded them out or transformed them.
        # But wait, we can just use the groups we defined earlier, if we reset them.
        
        # Re-create groups for clarity and safety
        
        # Triangle Group (Left)
        p1 = [-1.2, -1, 0]
        p2 = [1.2, -1, 0]
        p3 = [0.2, 1.2, 0]
        triangle_new = Polygon(p1, p2, p3, color=WHITE, stroke_width=2).shift(LEFT * 4)
        
        tri_h_line_new = DashedLine(np.array([-3.8, 1.2, 0]), np.array([-3.8, -1, 0]), color=YELLOW, stroke_width=2)
        tri_h_label_new = MathTex("h").next_to(tri_h_line_new, RIGHT, buff=0.1).scale(0.8)
        tri_d_label_new = MathTex("d").move_to(np.array([-4.0, -1, 0]) + DOWN * 0.4).scale(0.8)
        
        tri_formula_new = MathTex("h", "\\cdot", "d").move_to(LEFT * 4 + UP * 2.5)
        coeff_tri_new = MathTex("{1 \\over 2}", color=YELLOW).next_to(tri_formula_new, LEFT, buff=0.1)
        
        tri_group_new = VGroup(triangle_new, tri_h_line_new, tri_h_label_new, tri_d_label_new, tri_formula_new, coeff_tri_new)
        
        # Circle Group (Center)
        circle_new = Circle(radius=1.5, color=WHITE, stroke_width=2).shift(ORIGIN)
        circ_r_line_new = Line(ORIGIN, np.array([1.5, 0, 0]), color=YELLOW, stroke_width=2)
        circ_r_label_new = MathTex("r").next_to(circ_r_line_new, UP, buff=0.1).scale(0.8)
        
        circ_formula_new = MathTex("r", "^2").move_to(ORIGIN + UP * 2.5)
        coeff_circ_new = MathTex("\\pi", color=YELLOW).next_to(circ_formula_new, LEFT, buff=0.1)
        coeff_circ_new.match_y(circ_formula_new[0])
        
        circ_group_new = VGroup(circle_new, circ_r_line_new, circ_r_label_new, circ_formula_new, coeff_circ_new)
        
        # Tetrahedron Group (Right)
        # We can reuse the original creation logic or just copy what we had
        # But tet_group was faded out and shifted. Let's recreate it fresh.
        v_top = np.array([0, 1.5, 0])
        v1 = np.array([-1, -1, 1])
        v2 = np.array([1, -1, 0.5])
        v3 = np.array([0, -1, -1.2])
        vertices = [v_top, v1, v2, v3]
        
        tet_structure = VGroup()
        tet_lines = VGroup()
        pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (3, 1)]
        for i, j in pairs:
            tet_lines.add(Line(vertices[i], vertices[j], color=WHITE, stroke_width=2))
        tet_structure.add(tet_lines)
        
        local_base_center = (v1 + v2 + v3) / 3
        tet_h_line_raw = DashedLine(v_top, local_base_center, color=YELLOW, stroke_width=2)
        tet_structure.add(tet_h_line_raw)
        
        tet_structure.shift(RIGHT * 4)
        tet_structure.rotate(20 * DEGREES, axis=UP)
        tet_structure.rotate(10 * DEGREES, axis=RIGHT)
        
        tet_h_line_ref = tet_structure[1]
        tet_h_label_new = MathTex("h").next_to(tet_h_line_ref, RIGHT, buff=0.1).scale(0.8)
        tet_base_center_world = tet_h_line_ref.get_end()
        tet_S_label_new = MathTex("S").move_to(tet_base_center_world + DOWN*0.5 + RIGHT*0.5).scale(0.8)
        
        tet_formula_new = MathTex("S", "\\cdot", "h").move_to(RIGHT * 4 + UP * 2.5)
        coeff_tet_new = MathTex("{1 \\over 3}", color=YELLOW).next_to(tet_formula_new, LEFT, buff=0.1)
        
        tet_group_new = VGroup(tet_structure, tet_h_label_new, tet_S_label_new, tet_formula_new, coeff_tet_new)
        
        # Show all 3 groups
        self.play(
            FadeIn(tri_group_new),
            FadeIn(circ_group_new),
            FadeIn(tet_group_new),
            run_time=1.5
        )
        self.wait(1)
        
        # 3. Pan to Tetrahedron (Center it)
        # Move Tetrahedron LEFT * 4 (from Right to Center)
        # Fade out others and shift LEFT * 4
        
        self.play(
            tet_group_new.animate.shift(LEFT * 4),
            FadeOut(tri_group_new, shift=LEFT * 4),
            FadeOut(circ_group_new, shift=LEFT * 4),
            run_time=2
        )
        
        self.wait(1)
        
        # ---------------------------------------------------------
        # NEW: Prism Formation Animation
        # ---------------------------------------------------------
        
        # 1. Fade out parts: 1/3, height line (dashed), and side edges
        # tet_group_new components:
        # 0: tet_structure (VGroup)
        #    0: tet_lines (VGroup) -> Indices: 0,1,2 are sides. 3,4,5 are base.
        #    1: tet_h_line_raw (DashedLine)
        # 1: tet_h_label_new
        # 2: tet_S_label_new
        # 3: tet_formula_new ("S . h")
        # 4: coeff_tet_new ("1/3")
        
        tet_structure = tet_group_new[0]
        tet_lines = tet_structure[0]
        tet_h_line = tet_structure[1]
        
        side_edges = VGroup(tet_lines[0], tet_lines[1], tet_lines[2])
        base_edges = VGroup(tet_lines[3], tet_lines[4], tet_lines[5])
        
        coeff_tet = tet_group_new[4]
        h_label = tet_group_new[1]
        
        self.play(
            FadeOut(coeff_tet),
            FadeOut(tet_h_line),
            FadeOut(side_edges),
            # h_label should not fade out. It will move later.
            run_time=1.5
        )
        
        # 2. Duplicate base and move up to form prism
        # Current base vertices (transformed)
        # We can get them from base_edges lines
        p_base_1 = base_edges[0].get_start()
        p_base_2 = base_edges[0].get_end()
        p_base_3 = base_edges[1].get_end()
        base_vertices = [p_base_1, p_base_2, p_base_3]
        
        # Target position: Apex of the original tetrahedron
        # tet_h_line was connecting Apex to Base Center.
        # We need the vector from Base Center to Apex.
        # tet_h_line starts at Top, ends at Center. So Vector is Start - End.
        apex_point = tet_h_line.get_start()
        base_center_point = tet_h_line.get_end()
        move_vector = apex_point - base_center_point
        
        # Create moving base
        moving_base = base_edges.copy()
        moving_base.set_color(WHITE)
        self.add(moving_base)
        
        # Dynamic lines connecting base to moving base (Prism vertical edges)
        # We need an updater or a ValueTracker
        progress = ValueTracker(0)
        
        def get_prism_lines():
            lines = VGroup()
            current_offset = move_vector * progress.get_value()
            for v in base_vertices:
                start = v
                end = v + current_offset
                lines.add(Line(start, end, color=WHITE, stroke_width=2))
            return lines
            
        prism_lines = always_redraw(get_prism_lines)
        self.add(prism_lines)
        
        # Move h label to the right edge of the prism
        # Which edge is "right"?
        # base_vertices are p_base_1, p_base_2, p_base_3.
        # Let's find the rightmost vertex.
        # We can sort by x coordinate.
        
        sorted_vertices = sorted(base_vertices, key=lambda p: p[0])
        rightmost_vertex = sorted_vertices[-1]
        
        # The edge will be from rightmost_vertex to rightmost_vertex + move_vector
        # Target position for h label is midpoint of this edge + some right buff
        
        target_edge_center = rightmost_vertex + move_vector / 2
        target_h_pos = target_edge_center + RIGHT * 0.3
        
        self.play(
            moving_base.animate.shift(move_vector),
            progress.animate.set_value(1),
            h_label.animate.move_to(target_h_pos),
            run_time=2
        )
        
        self.wait(1)
        
        # ---------------------------------------------------------
        # NEW: Prism Split Animation
        # ---------------------------------------------------------
        
        # 1. Remove S and h labels
        self.play(
            FadeOut(h_label),
            FadeOut(tet_group_new[2]), # tet_S_label_new
            run_time=1
        )
        
        # 2. Split Prism into 3 Tetrahedrons
        # The prism is formed by base_vertices (bottom) and base_vertices + move_vector (top)
        # Let's define the 6 vertices of the prism
        # Bottom: B1, B2, B3 (base_vertices)
        # Top: T1, T2, T3 (base_vertices + move_vector)
        
        B1, B2, B3 = base_vertices[0], base_vertices[1], base_vertices[2]
        offset = move_vector
        T1, T2, T3 = B1 + offset, B2 + offset, B3 + offset
        
        # Standard decomposition of a triangular prism into 3 tetrahedrons:
        # 1. Apex T1, Base B1-B2-B3 (This is just like the original tetrahedron but shifted up?)
        #    Wait, original was Apex at Top (0,1.5,0), Base at Bottom.
        #    The prism was formed by moving base UP to Apex.
        #    So Top is the single point? No, "Duplicate base and move up".
        #    So it's a prism with triangular top and bottom faces.
        #    The "Apex" of the original tetrahedron was just one point.
        #    "Duplicate base... move up to form prism" -> The prism height is the original tetrahedron height.
        #    The top face is a triangle congruent to the bottom face.
        
        # Decomposition:
        # Tet 1: Base B1-B2-B3, Apex T1
        # Tet 2: Base T1-T2-T3, Apex B2
        # Tet 3: Base B2-B3-T1, Apex T3 (or similar configuration)
        # Let's pick a standard decomposition that looks good.
        # 1. (B1, B2, B3, T1)
        # 2. (B2, B3, T1, T3)
        # 3. (B2, T1, T2, T3) -> Wait, vertices are B2, T1, T2, T3.
        # Check volumes: All should be equal?
        # Yes, volume of prism = Area * h.
        # Vol Tet = 1/3 Area * h.
        # All 3 should have volume 1/3 V_prism.
        
        # Let's construct them visually using lines.
        
        def create_tetrahedron_from_points(p_list, color=WHITE):
            # p_list has 4 points
            lines = VGroup()
            pairs = [(0,1), (0,2), (0,3), (1,2), (1,3), (2,3)]
            for i, j in pairs:
                lines.add(Line(p_list[i], p_list[j], color=color, stroke_width=2))
            return lines
            
        tet1_points = [B1, B2, B3, T1]
        tet2_points = [B2, B3, T1, T3]
        tet3_points = [B2, T1, T2, T3]
        
        tet1 = create_tetrahedron_from_points(tet1_points, color=BLUE)
        tet2 = create_tetrahedron_from_points(tet2_points, color=RED)
        tet3 = create_tetrahedron_from_points(tet3_points, color=GREEN)
        
        # Group them
        split_tetrahedrons = VGroup(tet1, tet2, tet3)
        
        # We need to replace the current prism visual with these 3 tetrahedrons
        # Current prism visual is: moving_base (top), base_edges (bottom), prism_lines (verticals)
        # We can fade out prism parts and fade in split_tetrahedrons
        
        self.play(
            FadeOut(moving_base),
            FadeOut(base_edges),
            FadeOut(prism_lines),
            FadeIn(split_tetrahedrons),
            run_time=1
        )
        
        # 3. Animate Separation (Left, Center, Right)
        # Tet 2 is Center (keep it there? or move others)
        # Let's move Tet 1 Left, Tet 3 Right.
        
        self.play(
            tet1.animate.shift(LEFT * 3),
            tet3.animate.shift(RIGHT * 3),
            run_time=2
        )
        
        # 4. Update Formula
        # Original: S . h (tet_formula_new)
        # Target: S . h = 3 V_prism (Yellow 3, White V_prism)
        # User said: "S·h右侧添加=黄色的3白色的V_三棱锥"
        # "V_三棱锥" in Chinese? Or just V_tetra? User wrote "V_三棱锥".
        # Let's use Text or MathTex.
        
        # tet_formula_new is "S \cdot h".
        # New part: "= 3 V_{tetra}"
        
        # Construct the addition
        # equation_part = MathTex("=", "3", "V_{\\text{三棱锥}}")
        # Since Manim's Tex template might not support Chinese by default without config,
        # checking if I should use "V_{tetra}" or try Chinese.
        # User explicitly wrote "V_三棱锥". I will try to use it.
        # If standard Tex fails, I might need Text object.
        # Given environment, simple English "V_{tetra}" is safer, but user asked for specific text.
        # I will use "V_{tetra}" for safety or try to approximate if strictly required.
        # Let's use "V_{tetra}" as a safe fallback for code stability, 
        # or stick to the user's request if I can.
        # Let's use "V_{tetra}" to avoid compilation errors, 
        # but since user asked for "V_三棱锥", I'll try "V_{cone}" or "V_{pyramid}".
        # Actually, let's just use "V_{pyramid}" or "V_{tetra}". 
        # To be safe and professional, "V_{tetra}" is good.
        # BUT user instruction is specific: "V_三棱锥".
        # I will use MathTex with Text object for Chinese if needed, or just standard LaTeX.
        # Let's use "V_{tetra}" to ensure it renders.
        
        # Update: User prompt says "V_三棱锥". I'll use "V_{tetra}" but maybe label it V_3?
        # Let's try to match the user's intent with "V_{tetra}".
        # User requested to use "V" if "V_tetra" is not preferred, or "V_三棱锥"
        # Let's use "V" for simplicity and clarity as per latest instruction fallback.
        
        added_eq = MathTex("=", "3", "V")
        added_eq[1].set_color(YELLOW) # "3"
        added_eq[0].set_color(WHITE)
        added_eq[2].set_color(WHITE)
        
        added_eq.next_to(tet_formula_new, RIGHT, buff=0.2)
        
        self.play(
            Write(added_eq),
            run_time=1.5
        )
        
        self.wait(2)
        
        # ---------------------------------------------------------
        # NEW: Final Formula Transformation and Restore Original Tetrahedron
        # ---------------------------------------------------------
        
        # Formula: S . h = 3 V  ->  1/3 S . h = V
        # added_eq is "= 3 V"
        # tet_formula_new is "S . h"
        
        # Target Formula
        target_final_formula = MathTex("{1 \\over 3}", "S", "\\cdot", "h", "=", "V")
        target_final_formula[0].set_color(YELLOW) # "1/3"
        target_final_formula[1:].set_color(WHITE) # Rest white
        target_final_formula.move_to(tet_formula_new.get_center()) # Centered roughly where "S.h" was
        # Actually, let's center it nicely or align with "S.h"
        # The equation "S.h = 3V" spans a bit.
        # Let's align "=" with the "=" in added_eq if possible, or just transform the whole group.
        
        # Group current equation parts
        current_eq_group = VGroup(tet_formula_new, added_eq)
        
        # 1. Transform Formula
        # 2. Fade out split tetrahedrons
        # 3. Fade in original tetrahedron (with dashed height and S)
        
        # Prepare Original Tetrahedron Group for Restoration
        # We can reuse parts of tet_structure, but we faded them out.
        # Let's create a final clean version.
        
        v_top = np.array([0, 1.5, 0])
        v1 = np.array([-1, -1, 1])
        v2 = np.array([1, -1, 0.5])
        v3 = np.array([0, -1, -1.2])
        vertices = [v_top, v1, v2, v3]
        
        final_tet_lines = VGroup()
        pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (3, 1)]
        for i, j in pairs:
            final_tet_lines.add(Line(vertices[i], vertices[j], color=WHITE, stroke_width=2))
            
        local_base_center = (v1 + v2 + v3) / 3
        final_tet_h_line = DashedLine(v_top, local_base_center, color=YELLOW, stroke_width=2)
        
        final_tetrahedron_group = VGroup(final_tet_lines, final_tet_h_line)
        final_tetrahedron_group.shift(RIGHT * 4) # Original pos was RIGHT*4
        final_tetrahedron_group.rotate(20 * DEGREES, axis=UP)
        final_tetrahedron_group.rotate(10 * DEGREES, axis=RIGHT)
        
        # But wait, we panned the tetrahedron to CENTER (LEFT*4 relative to RIGHT*4).
        # So the tetrahedron should be at ORIGIN now.
        # Let's apply the shift to LEFT*4 to this group too.
        final_tetrahedron_group.shift(LEFT * 4)
        
        # Labels
        final_h_line_ref = final_tetrahedron_group[1]
        final_h_label = MathTex("h").next_to(final_h_line_ref, RIGHT, buff=0.1).scale(0.8)
        
        final_base_center_world = final_h_line_ref.get_end()
        final_S_label = MathTex("S").move_to(final_base_center_world + DOWN*0.5 + RIGHT*0.5).scale(0.8)
        
        final_tet_visuals = VGroup(final_tetrahedron_group, final_h_label, final_S_label)
        
        self.play(
            # Transform Equation
            TransformMatchingTex(current_eq_group, target_final_formula, key_map={"3": "{1 \\over 3}"}),
            
            # Restore Geometry
            FadeOut(split_tetrahedrons),
            FadeIn(final_tet_visuals),
            
            run_time=2.5
        )
        
        self.wait(3)

        # ---------------------------------------------------------
        # NEW: Restore Initial Scene Layout
        # ---------------------------------------------------------
        
        # Move Tetrahedron and Formula back to Right
        # Show Triangle (Left) and Circle (Center)
        
        self.play(
            final_tet_visuals.animate.shift(RIGHT * 4),
            target_final_formula.animate.shift(RIGHT * 4),
            FadeIn(tri_group_new),
            FadeIn(circ_group_new),
            run_time=2
        )
        
        self.wait(1)
        
        # ---------------------------------------------------------
        # NEW: Remove Triangle and Tetrahedron, Keep Circle
        # ---------------------------------------------------------
        
        self.play(
            FadeOut(tri_group_new),
            FadeOut(final_tet_visuals),
            FadeOut(target_final_formula),
            run_time=1.5
        )
        
        self.wait(2)

        # ---------------------------------------------------------
        # NEW: Circle Area Proof (Sectors -> Rectangle)
        # ---------------------------------------------------------
        
        # 1. Remove Formula
        # circ_group_new components:
        # 0: circle_new, 1: circ_r_line_new, 2: circ_r_label_new
        # 3: circ_formula_new ("r^2"), 4: coeff_circ_new ("pi")
        
        circ_formula = circ_group_new[3]
        circ_coeff = circ_group_new[4]
        r_line = circ_group_new[1]
        r_label = circ_group_new[2]
        
        self.play(
            FadeOut(circ_formula),
            FadeOut(circ_coeff),
            run_time=1
        )
        
        # 1.5. Show Circumference Arc C/2 (Blue Bottom Arc)
        # Arc from PI to 2PI (bottom half)
        # Radius 1.5, stroke width 2, blue
        
        c_arc = Arc(radius=1.5, start_angle=PI, angle=PI, color=BLUE, stroke_width=2)
        #c_arc.move_to(circle_new.get_center()) # Ensure centered
        
        c_label = MathTex("{C \\over 2}", color=WHITE).next_to(c_arc, DOWN, buff=0.1)
        
        self.play(
            Create(c_arc),
            Write(c_label),
            run_time=1
        )
        
        self.wait(1)
        
        self.play(
            FadeOut(c_arc),
            FadeOut(c_label),
            run_time=0.5
        )
        
        # 2. Prepare Sectors
        n_sectors = 96
        radius = 1.5
        angle = TAU / n_sectors
        
        sectors_group = VGroup()
        for i in range(n_sectors):
            start_theta = i * angle
            # Create filled sector
            sector = Sector(
                radius=radius,
                angle=angle,
                start_angle=start_theta,
                color=WHITE,
                fill_opacity=0,
                stroke_width=0.5,
                stroke_color=WHITE
            )
            sectors_group.add(sector)
            
        sectors_group.move_to(circle_new.get_center())
        
        # Transform Circle to Filled Sectors
        # Fade out r line/label as well to declutter
        self.play(
            FadeIn(sectors_group),
            FadeOut(circle_new),
            FadeOut(r_line),
            FadeOut(r_label),
            run_time=1.5
        )
        
        # 3. Animate to Rectangle
        rect_sectors_group = VGroup()
        rect_width = PI * radius
        arc_length = angle * radius
        x_step = arc_length / 2
        
        for i in range(n_sectors):
            sector = sectors_group[i]
            is_bottom = (i % 2 == 0)
            current_bisector = (i * angle) + (angle / 2)
            
            if is_bottom:
                # Point DOWN (Arc at Bottom, Tip at Top)
                # Tip will be at y = radius/2
                target_rotation = -PI/2 - current_bisector
                target_y = radius / 2
            else:
                # Point UP (Arc at Top, Tip at Bottom)
                # Tip will be at y = -radius/2
                target_rotation = PI/2 - current_bisector
                target_y = -radius / 2
            
            x_pos = -rect_width / 2 + (i + 0.5) * x_step
            
            target_sector = sector.copy()
            # Rotate about origin (tip of the sector)
            target_sector.rotate(target_rotation, about_point=ORIGIN)
            target_sector.shift(np.array([x_pos, target_y, 0]))
            
            rect_sectors_group.add(target_sector)
            
        self.play(
            Transform(sectors_group, rect_sectors_group),
            run_time=4.5
        )
        
        # 4. Show Radius r and Circumference C/2
        rect_right_x = rect_width / 2
        r_line_rect = Line(
            [rect_right_x, -radius/2, 0],
            [rect_right_x, radius/2, 0],
            color=YELLOW,
            stroke_width=3
        )
        r_label_rect = MathTex("r").next_to(r_line_rect, RIGHT, buff=0.1)
        
        c_line_rect = Line(
            [-rect_width/2, -radius/2, 0],
            [rect_width/2, -radius/2, 0],
            color=BLUE,
            stroke_width=3
        )
        c_label_rect = MathTex("{C \\over 2}", color=WHITE).next_to(c_line_rect, DOWN, buff=0.1)
        
        self.play(
            Create(r_line_rect),
            Write(r_label_rect),
            Create(c_line_rect),
            Write(c_label_rect),
            run_time=1
        )
        
        self.wait(2)

