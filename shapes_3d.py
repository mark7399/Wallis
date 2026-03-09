from manim import *

class Shapes3DScene(ThreeDScene):
    def construct(self):
        # Setting background color
        self.camera.background_color = "#16161d"
        
        # Style configuration
        stroke_width = 2
        color = WHITE
        
        # 1. Left: Triangle (Not equilateral, standing up)
        # Defined in XY plane so it "stands up" relative to the camera
        p1 = [-1.2, -1, 0]
        p2 = [1.2, -1, 0]
        p3 = [0.2, 1.2, 0] # Offset x to make it non-equilateral
        triangle = Polygon(p1, p2, p3, color=color, stroke_width=stroke_width)
        triangle.shift(LEFT * 4)
        
        # 2. Middle: Circle (Standing up)
        circle = Circle(radius=1.5, color=color, stroke_width=stroke_width)
        circle.shift(ORIGIN)
        
        # 3. Right: Tetrahedron (Wireframe, non-equilateral base, side view)
        # Define vertices
        # Apex
        v_top = np.array([0, 1.5, 0])
        # Base vertices (in XZ plane roughly, shifted down)
        # Using irregular coordinates to ensure non-equilateral base
        v1 = np.array([-1, -1, 1])
        v2 = np.array([1, -1, 0.5])
        v3 = np.array([0, -1, -1.2])
        
        vertices = [v_top, v1, v2, v3]
        
        # Create lines connecting all pairs of vertices
        # Use a temporary group to hold all pyramid-related objects including height line
        # to ensure they are transformed together, maintaining relative positions.
        pyramid_structure_group = VGroup()
        
        # Tetrahedron lines
        tet_lines_group = VGroup()
        pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (3, 1)]
        
        # Store edges to access them later (for fading out specific ones)
        # Indices in tet_lines_group:
        # 0: (0,1) - side
        # 1: (0,2) - side
        # 2: (0,3) - side
        # 3: (1,2) - base
        # 4: (2,3) - base
        # 5: (3,1) - base
        
        for i, j in pairs:
            line = Line(vertices[i], vertices[j], color=color, stroke_width=stroke_width)
            tet_lines_group.add(line)
        
        pyramid_structure_group.add(tet_lines_group)
            
        # Prepare Height h (hidden initially)
        # Recalculate local center based on vertices variables
        local_base_center = (v1 + v2 + v3) / 3
        # Create the line locally
        tet_h_line_raw = DashedLine(v_top, local_base_center, color=YELLOW, stroke_width=2)
        pyramid_structure_group.add(tet_h_line_raw)
        
        # Group and position (apply transforms to the WHOLE group)
        pyramid_structure_group.shift(RIGHT * 4)
        
        # Rotate slightly to give a better "side view" 3D perspective
        # so it doesn't look like a flat triangle from the front
        pyramid_structure_group.rotate(20 * DEGREES, axis=UP)
        pyramid_structure_group.rotate(10 * DEGREES, axis=RIGHT)
        
        # Now extract the transformed parts
        tetrahedron_group = pyramid_structure_group[0]
        tet_h_line = pyramid_structure_group[1]
        
        # Add everything to scene
        self.add(triangle, circle, tetrahedron_group)
        
        # Optional: Add creation animation
        self.play(
            Create(triangle),
            Create(circle),
            Create(tetrahedron_group),
            run_time=2
        )
        self.wait(2)
        
        # --- New Animation from 4th second ---
        
        # ---------------------------------------------------------
        # 1. Triangle Annotations
        # ---------------------------------------------------------
        # Height h: From top vertex to base line
        tri_top = np.array([-3.8, 1.2, 0])
        tri_foot = np.array([-3.8, -1, 0])
        tri_h_line = DashedLine(tri_top, tri_foot, color=YELLOW, stroke_width=2)
        tri_h_label = MathTex("h").next_to(tri_h_line, RIGHT, buff=0.1).scale(0.8)
        
        # Base d: The segment at y=-1
        tri_base_center = np.array([-4.0, -1, 0])
        tri_d_label = MathTex("d").move_to(tri_base_center + DOWN * 0.4).scale(0.8)
        
        # ---------------------------------------------------------
        # 2. Circle Annotations
        # ---------------------------------------------------------
        # Radius r
        # Center ORIGIN. Line to right.
        circ_r_line = Line(ORIGIN, np.array([1.5, 0, 0]), color=YELLOW, stroke_width=2)
        circ_r_label = MathTex("r").next_to(circ_r_line, UP, buff=0.1).scale(0.8)
        
        # ---------------------------------------------------------
        # 3. Tetrahedron Annotations
        # ---------------------------------------------------------
        # Height h: Apex to Base Center
        # Use the already transformed tet_h_line from pyramid_structure_group
        
        tet_h_label = MathTex("h").next_to(tet_h_line, RIGHT, buff=0.1).scale(0.8)
        
        # Base S: Just place an S near the bottom
        # Let's put it near the base center (transformed)
        tet_base_center_world = tet_h_line.get_end()
        tet_S_label = MathTex("S").move_to(tet_base_center_world + DOWN*0.5 + RIGHT*0.5).scale(0.8)
        
        
        # Play Creation of annotations
        self.play(
            Create(tri_h_line), Write(tri_h_label),
            Write(tri_d_label),
            Create(circ_r_line), Write(circ_r_label),
            Create(tet_h_line), Write(tet_h_label),
            Write(tet_S_label),
            run_time=2
        )
        
        # ---------------------------------------------------------
        # 4. Formulas Animation
        # ---------------------------------------------------------
        
        # Targets
        y_level = 2.5
        
        # Triangle: h * d
        tri_formula = MathTex("h", "\\cdot", "d").move_to(LEFT * 4 + UP * y_level)
        
        # Circle: r^2
        circ_formula = MathTex("r", "^2").move_to(ORIGIN + UP * y_level)
        
        # Tetrahedron: S * h
        tet_formula = MathTex("S", "\\cdot", "h").move_to(RIGHT * 4 + UP * y_level)
        
        # Copies for animation
        tri_h_copy = tri_h_label.copy()
        tri_d_copy = tri_d_label.copy()
        
        circ_r_copy = circ_r_label.copy()
        
        tet_S_copy = tet_S_label.copy()
        tet_h_copy = tet_h_label.copy()
        
        self.play(
            # Triangle
            Transform(tri_h_copy, tri_formula[0]),
            FadeIn(tri_formula[1]),
            Transform(tri_d_copy, tri_formula[2]),
            
            # Circle
            Transform(circ_r_copy, circ_formula[0]),
            FadeIn(circ_formula[1]), # The squared symbol
            
            # Tetrahedron
            Transform(tet_S_copy, tet_formula[0]),
            FadeIn(tet_formula[1]),
            Transform(tet_h_copy, tet_formula[2]),
            
            run_time=2
        )
        
        # ---------------------------------------------------------
        # 5. Coefficients Animation
        # ---------------------------------------------------------
        
        # 1/2
        coeff_tri = MathTex("{1 \\over 2}", color=YELLOW).next_to(tri_formula, LEFT, buff=0.1)
        
        # pi
        # Align pi with the r^2 formula vertically
        coeff_circ = MathTex("\\pi", color=YELLOW).next_to(circ_formula, LEFT, buff=0.1)
        coeff_circ.match_y(circ_formula[0]) # Force alignment with 'r'
        
        # 1/3
        coeff_tet = MathTex("{1 \\over 3}", color=YELLOW).next_to(tet_formula, LEFT, buff=0.1)
        
        self.play(
            Write(coeff_tri),
            Write(coeff_circ),
            Write(coeff_tet),
            run_time=1.5
        )
        
        # Wait until 12s roughly
        self.wait(2.5)
        
        # =========================================================
        # NEW ANIMATIONS (From ~12s)
        # =========================================================
        
        # ---------------------------------------------------------
        # PREPARATION FOR ALL ANIMATIONS
        # ---------------------------------------------------------
        
        # --- Triangle Prep ---
        # 1.1 Replace triangle with separate lines
        tri_vertices = triangle.get_vertices()
        tri_base_line = Line(tri_vertices[0], tri_vertices[1], color=color, stroke_width=stroke_width)
        tri_side1 = Line(tri_vertices[1], tri_vertices[2], color=color, stroke_width=stroke_width)
        tri_side2 = Line(tri_vertices[2], tri_vertices[0], color=color, stroke_width=stroke_width)
        
        self.add(tri_base_line, tri_side1, tri_side2)
        self.remove(triangle)
        
        # 1.2 Prepare elements for morphing
        tri_h_solid = Line(tri_top, tri_foot, color=WHITE, stroke_width=stroke_width)
        target_left_x = tri_vertices[0][0] # -5.2
        target_right_x = tri_vertices[1][0] # -2.8
        
        tri_base_top = tri_base_line.copy()
        tri_h_left = tri_h_solid.copy()
        tri_h_right = tri_h_solid.copy()
        
        # Setup initial state for Triangle
        self.add(tri_h_left, tri_h_right)
        self.add(tri_base_top)
        self.remove(tri_h_line)
        
        # --- Circle Prep ---
        # 2.1 Create 4 perpendicular diameter lines (Cross shape)
        diam_vert = Line(DOWN * 1.5, UP * 1.5, color=WHITE, stroke_width=stroke_width)
        diam_horiz = Line(LEFT * 1.5, RIGHT * 1.5, color=WHITE, stroke_width=stroke_width)
        
        # 2.2 Split into 4 sides of square
        start_vert_1 = diam_vert.copy()
        start_vert_2 = diam_vert.copy()
        start_horiz_1 = diam_horiz.copy()
        start_horiz_2 = diam_horiz.copy()
        
        # Target lines for Circle -> Square
        target_left = Line(np.array([-1.5, -1.5, 0]), np.array([-1.5, 1.5, 0]), color=WHITE, stroke_width=stroke_width)
        target_right = Line(np.array([1.5, -1.5, 0]), np.array([1.5, 1.5, 0]), color=WHITE, stroke_width=stroke_width)
        target_top = Line(np.array([-1.5, 1.5, 0]), np.array([1.5, 1.5, 0]), color=WHITE, stroke_width=stroke_width)
        target_bottom = Line(np.array([-1.5, -1.5, 0]), np.array([1.5, -1.5, 0]), color=WHITE, stroke_width=stroke_width)
        
        new_circ_formula = MathTex("d", "\\cdot", "d").move_to(circ_formula.get_center())
        
        # --- Tetrahedron Prep ---
        # 3.1 Separate lines
        # Indices: 0,1,2 are sides. 3,4,5 are base.
        side_lines = VGroup(tet_lines_group[0], tet_lines_group[1], tet_lines_group[2])
        base_lines = VGroup(tet_lines_group[3], tet_lines_group[4], tet_lines_group[5])
        
        # Duplicate base
        base_copy = base_lines.copy()
        
        # Vertices for prism lines
        p_base_1 = base_lines[0].get_start()
        p_base_2 = base_lines[0].get_end()
        p_base_3 = base_lines[1].get_end() 
        base_vertices = [p_base_1, p_base_2, p_base_3]
        
        apex_point = tet_h_line.get_start()
        base_center_point = tet_h_line.get_end()
        move_vector = apex_point - base_center_point
        
        # Create ValueTracker for prism lines progress
        progress = ValueTracker(0)
        
        def get_prism_lines():
            lines = VGroup()
            offset = move_vector * progress.get_value()
            for v in base_vertices:
                start = v
                end = v + offset
                lines.add(Line(start, end, color=WHITE, stroke_width=stroke_width))
            return lines
            
        prism_lines = always_redraw(get_prism_lines)
        self.add(prism_lines)
        self.add(base_copy)
        
        # ---------------------------------------------------------
        # SIMULTANEOUS ANIMATION
        # ---------------------------------------------------------
        
        # Note: We need to coordinate the circle steps carefully.
        # Circle Step 1: Grow Cross, Fade Radius.
        # Circle Step 2: Move to Square, Fade Circle/Pi/r, Change Formula.
        # Circle Step 3: Scale Square, Change Label/Formula.
        
        # Triangle Step 1: Morph to Rectangle.
        # Tetrahedron Step 1: Fade sides, Lift Base.
        
        # The user wants "start simultaneous performance".
        # It's hard to sync completely different phased animations perfectly in one go without AnimationGroup with lags.
        # But we can try to group them by logical phases.
        
        # PHASE 1: Initial Transformation / Setup
        # - Triangle: Fade sides/coeff, Move base/h lines.
        # - Circle: Grow Cross.
        # - Tetrahedron: Fade sides/coeff/h, Lift Base.
        
        self.play(
            # --- Triangle ---
            FadeOut(tri_side1),
            FadeOut(tri_side2),
            FadeOut(coeff_tri),
            tri_base_top.animate.shift(UP * 2.2),
            tri_h_left.animate.move_to([target_left_x, 0.1, 0]),
            tri_h_right.animate.move_to([target_right_x, 0.1, 0]),
            tri_h_label.animate.move_to([target_right_x + 0.3, 0.1, 0]),
            
            # --- Circle (Step 1: Grow Cross) ---
            # Use FadeIn with scale to simulate growth from center reliably
            FadeIn(diam_vert, scale=0.01),
            FadeIn(diam_horiz, scale=0.01),
            FadeOut(circ_r_line),
            
            # --- Tetrahedron ---
            FadeOut(coeff_tet),
            FadeOut(tet_h_line),
            FadeOut(tet_h_label),
            FadeOut(side_lines),
            base_copy.animate.shift(move_vector),
            progress.animate.set_value(1),
            
            run_time=3
        )
        
        # PHASE 2: Circle Morphing to Square (Triangle/Tetrahedron are done)
        # We need to setup the 4 lines for circle first.
        self.add(start_vert_1, start_vert_2, start_horiz_1, start_horiz_2)
        self.remove(diam_vert, diam_horiz)
        
        self.play(
            # --- Circle (Step 2: To Square) ---
            Transform(start_vert_1, target_left),
            Transform(start_vert_2, target_right),
            Transform(start_horiz_1, target_top),
            Transform(start_horiz_2, target_bottom),
            FadeOut(circle),
            FadeOut(coeff_circ),
            circ_r_label.animate.move_to(np.array([0, -1.7, 0])).become(MathTex("d").move_to(np.array([0, -1.7, 0]))),
            FadeOut(circ_r_copy),
            FadeOut(circ_formula[1]),
            FadeIn(new_circ_formula),
            
            run_time=2
        )
        
        # PHASE 3: Circle Scaling (Triangle/Tetrahedron done)
        square_lines = VGroup(start_vert_1, start_vert_2, start_horiz_1, start_horiz_2)
        final_circ_formula = MathTex("r", "\\cdot", "r").move_to(new_circ_formula.get_center())
        
        self.play(
            # --- Circle (Step 3: Scale) ---
            square_lines.animate.scale(0.5, about_point=np.array([1.5, 1.5, 0])),
            circ_r_label.animate.move_to(np.array([0.75, -0.2, 0])).become(MathTex("r").move_to(np.array([0.75, -0.2, 0]))),
            TransformMatchingTex(new_circ_formula, final_circ_formula),
            
            run_time=2
        )
        
        self.wait(3)
        
        # ---------------------------------------------------------
        # RESTORE CIRCLE ANIMATION (From 22s)
        # ---------------------------------------------------------
        
        # "把中间的小正方形还原成原来的圆"
        # "包括原来的黄色半径和上方公式的pi，r·r也还原为r^2"
        
        # 1. Fade out square sides
        # 2. Fade in Circle, Radius line, Coefficient pi
        # 3. Restore Formula to pi r^2 (use circ_formula copy logic)
        
        # Recreate elements to fade in
        circle_restored = Circle(radius=1.5, color=color, stroke_width=stroke_width).shift(ORIGIN)
        circ_r_line_restored = Line(ORIGIN, np.array([1.5, 0, 0]), color=YELLOW, stroke_width=2)
        coeff_circ_restored = MathTex("\\pi", color=YELLOW).next_to(circ_formula, LEFT, buff=0.1)
        coeff_circ_restored.match_y(circ_formula[0])
        
        # Formula: r . r -> r^2
        # final_circ_formula is "r . r"
        # circ_formula was "r ^2" (we faded it out, but can recreate or fade in)
        
        # Need to position circ_formula correctly?
        # circ_formula was at ORIGIN + UP * y_level.
        # Let's just create a new one to be safe.
        formula_restored = MathTex("r", "^2").move_to(ORIGIN + UP * y_level)
        
        # r label position: currently at [0.75, -0.2, 0]
        # Needs to go back to next to radius line: UP buff 0.1
        r_label_restored = MathTex("r").next_to(circ_r_line_restored, UP, buff=0.1).scale(0.8)
        
        self.play(
            # Transform square to circle
            ReplacementTransform(square_lines, circle_restored),
            
            # Create Radius line
            Create(circ_r_line_restored),
            
            # Write Pi coefficient
            Write(coeff_circ_restored),
            
            # Restore r label position
            circ_r_label.animate.move_to(r_label_restored.get_center()),
            
            # Restore Formula
            TransformMatchingTex(final_circ_formula, formula_restored),
            
            run_time=3
        )
        
        self.wait(3)
