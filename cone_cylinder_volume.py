from manim import *

class ConeCylinderVolume(ThreeDScene):
    def construct(self):
        # 1. Camera Configuration
        # Side view with slight elevation to show 3D structure
        self.set_camera_orientation(phi=-15 * DEGREES, theta=-90 * DEGREES)
        
        # 2. Objects Configuration
        radius = 1.5
        height = 3.0
        # Use built-in blue grid texture style (opacity + checkerboard or just wireframe)
        # Using checkerboard_colors=[BLUE_D, BLUE_E] creates the grid effect seen in other files
        
        # Cone (Left)
        cone = Cone(
            base_radius=radius,
            height=height,
            direction=UP,
            checkerboard_colors=[BLUE_D, BLUE_E],
            fill_opacity=0.5,
            resolution=(24, 24)
        )
        # Position: Left side
        cone.move_to(LEFT * 3.5)
        
        # Cylinder (Right)
        cylinder = Cylinder(
            radius=radius,
            height=height,
            direction=UP,
            checkerboard_colors=[BLUE_D, BLUE_E],
            fill_opacity=0.5,
            resolution=(24, 24)
        )
        # Position: Right side
        cylinder.move_to(RIGHT * 3.5)
        
        # 3. Text (Center)
        # Fixed in frame (2D overlay)
        eq_sign = MathTex("=").scale(2)
        fraction = MathTex(r"\frac{1}{3}", color=YELLOW).scale(2)
        
        text_group = VGroup(eq_sign, fraction).arrange(RIGHT, buff=0.5)
        text_group.to_edge(UP, buff=3) # Positioned higher or centered? User said "screen middle"
        text_group.center() # Center of screen
        
        # Add objects to scene
        self.add(cone, cylinder)
        self.add_fixed_in_frame_mobjects(text_group)
        
        # 4. Animation
        # Rotate both objects around their vertical axis (UP)
        # Duration: 3 seconds
        
        self.play(
            Rotate(cone, angle=2*PI, axis=UP, about_point=cone.get_center()),
            Rotate(cylinder, angle=2*PI, axis=UP, about_point=cylinder.get_center()),
            run_time=12,
            rate_func=linear
        )
        
        # 5. Transform to Prism (Next 2 seconds)
        # Create a Triangular Prism (General triangle base)
        prism_height = height
        # Define general triangle points in XZ plane
        # A bit irregular but centered roughly
        # y level will be set dynamically
        base_coords = [
            [1.5, 0, 0.5],    # Vertex 1
            [-1.2, 0, 1.5],   # Vertex 2
            [-0.8, 0, -1.5]   # Vertex 3
        ]
        
        def get_prism_points(y_level):
            return [[x, y_level, z] for x, y, z in base_coords]

        bottom_points = get_prism_points(-prism_height/2)
        top_points = get_prism_points(prism_height/2)
        
        # Create Faces for Prism
        # Use exact construction logic as split pieces to ensure size match
        # Vertices are bottom_points (A, B, C) and top_points (D, E, F)
        
        # A, B, C = bottom_points[0], [1], [2]
        # D, E, F = top_points[0], [1], [2]
        
        A_pt, B_pt, C_pt = bottom_points[0], bottom_points[1], bottom_points[2]
        D_pt, E_pt, F_pt = top_points[0], top_points[1], top_points[2]
        
        prism_group = VGroup()
        
        # We construct it exactly like piece1 + piece2 but unified
        # Or just standard faces. The key is NOT to call move_to(ORIGIN) if it shifts the center unexpectedly
        # relative to the vertices we defined.
        
        # However, we defined points centered at x=0, z=0 roughly?
        # base_coords are: [1.5, 0, 0.5], [-1.2, 0, 1.5], [-0.8, 0, -1.5]
        # Their centroid might not be exactly (0,0,0).
        # If we run prism_group.move_to(ORIGIN), it shifts the vertices visually.
        # But later we use A_pt, B_pt etc. which are the ORIGINAL coordinates.
        # This causes the mismatch! The prism on screen is shifted, but the cut lines use original coords.
        
        # FIX: Define points such that they ARE centered, or don't shift the prism group.
        # Let's shift the base_coords to be centered first.
        
        base_coords_arr = np.array(base_coords)
        centroid_base = np.mean(base_coords_arr, axis=0)
        # Shift base coords to center
        base_coords_centered = base_coords_arr - centroid_base
        
        # Update get_prism_points to use centered coords
        def get_prism_points(y_level):
             return [[x, y_level, z] for x, y, z in base_coords_centered]

        bottom_points = get_prism_points(-prism_height/2)
        top_points = get_prism_points(prism_height/2)
        
        # Re-assign points with new centered values
        A_pt, B_pt, C_pt = bottom_points[0], bottom_points[1], bottom_points[2]
        D_pt, E_pt, F_pt = top_points[0], top_points[1], top_points[2]
        
        # Side faces
        # Face ABED
        p_abed = Polygon(A_pt, B_pt, E_pt, D_pt, color=BLUE, fill_opacity=0.5, fill_color=BLUE_E, stroke_width=1)
        # Face BCFE
        p_bcfe = Polygon(B_pt, C_pt, F_pt, E_pt, color=BLUE, fill_opacity=0.5, fill_color=BLUE_E, stroke_width=1)
        # Face CADF
        p_cadf = Polygon(C_pt, A_pt, D_pt, F_pt, color=BLUE, fill_opacity=0.5, fill_color=BLUE_E, stroke_width=1)
        
        # Top and Bottom faces
        base_bottom = Polygon(A_pt, B_pt, C_pt, color=BLUE, fill_opacity=0.5, fill_color=BLUE_D, stroke_width=1)
        base_top = Polygon(D_pt, E_pt, F_pt, color=BLUE, fill_opacity=0.5, fill_color=BLUE_D, stroke_width=1)
        
        prism_group.add(p_abed, p_bcfe, p_cadf, base_bottom, base_top)
        
        # Now prism_group is naturally centered because points are centered.
        # No need to move_to(ORIGIN).
        
        self.play(
            FadeOut(cone),
            FadeOut(text_group),
            ReplacementTransform(cylinder, prism_group),
            run_time=1
        )
        
        # Wait 4 seconds (13s -> 17s)
        self.wait(4)

        
        # 6. Prism vs Pyramid (Next 1 second: 17s -> 18s)
        # Move Prism Left, Question Mark Center, Pyramid Right
        
        # Create Pyramid
        # Same base as prism
        # Peak at top center (or above centroid)
        # Let's align peak with the "top center" of the prism's bounding box logic, 
        # effectively x=0, z=0 relative to the group center.
        
        pyramid_height = height
        
        # Pyramid Vertices (Local coords, before shifting right)
        # Base points are same as prism bottom
        pyra_base_points = bottom_points
        # Peak point: Let's choose the centroid of the top base for symmetry, 
        # or just (0, height/2, 0) if we assume centered.
        pyra_peak = [0, pyramid_height/2, 0]
        
        pyramid_group = VGroup()
        
        # Base face
        pyra_base = Polygon(*pyra_base_points, color=BLUE, fill_opacity=0.5, fill_color=BLUE_D, stroke_width=1)
        pyramid_group.add(pyra_base)
        
        # Side faces (3 triangles connecting base edge to peak)
        colors = [BLUE_D, BLUE_E]
        for i in range(3):
            p1 = pyra_base_points[i]
            p2 = pyra_base_points[(i+1)%3]
            p3 = pyra_peak
            
            face = Polygon(p1, p2, p3, color=BLUE, fill_opacity=0.5, fill_color=colors[i%2], stroke_width=1)
            pyramid_group.add(face)
            
        # Initial position of pyramid (start at center then move? or just appear at right?)
        # User says: "Prism moves left, Question Mark center, Pyramid Right"
        # Best flow: Move prism left. Fade in Q and Pyramid.
        
        pyramid_group.move_to(RIGHT * 3.5)
        
        # Question Mark
        q_mark = Text("?", color=WHITE).scale(2)
        # We will add it later as a fixed mobject
        self.add_fixed_in_frame_mobjects(q_mark)
        # q_mark needs to start invisible if we want to Write/FadeIn it
        # But add_fixed_in_frame_mobjects adds it to scene immediately.
        # So we should set opacity to 0 first or just use Write inside play.
        # Wait, add_fixed_in_frame_mobjects adds it to the mobjects list.
        # If we want to animate its appearance, we should not add it or add it with opacity 0.
        # But `Write` works on mobjects not in scene? Yes.
        # Actually `add_fixed_in_frame_mobjects` is for 3D scene overlay.
        # Let's remove it from scene first then play Write.
        self.remove(q_mark)
        
        # Simultaneous animation (17s -> 18s)
        self.play(
            prism_group.animate.shift(LEFT * 3.5),
            FadeIn(pyramid_group),
            Write(q_mark),
            run_time=1
        )
        
        # Wait 2 seconds (18s -> 20s)
        self.wait(2)
        
        # 7. Move Prism to Center & Remove Others (Next 1 second)
        self.play(
            FadeOut(q_mark),
            FadeOut(pyramid_group),
            prism_group.animate.shift(RIGHT * 3.5),
            run_time=1
        )
        
        # 7.5 Mark Vertices (A, B, C, D, E, F)
        # Vertices are at bottom_points and top_points
        # Bottom: A, B, C
        # Top: D, E, F
        
        labels = VGroup()
        
        # Helper to create and position label
        def create_label(text, point, y_offset=0):
            # Calculate radial direction for offset in XZ plane
            # Point is [x, y, z]
            # BUT: point is the ORIGINAL coordinate. 
            # The prism is now at ORIGIN (moved back in step 7).
            # So the original coords ARE valid relative to prism center.
            # IF the prism is at ORIGIN.
            
            x, y, z = point
            radial_vector = np.array([x, 0, z])
            # Normalize
            norm = np.linalg.norm(radial_vector)
            if norm > 0:
                direction = radial_vector / norm
            else:
                direction = RIGHT
            
            # Position: point + direction * 0.4
            pos = np.array(point) + direction * 0.4 + np.array([0, y_offset, 0])
            
            lbl = Text(text, color=WHITE).scale(0.5)
            lbl.move_to(pos)
            # Optional: rotate to face camera if needed. 
            # Assuming camera looks along Z axis (roughly), text in XY plane is fine.
            return lbl

        # Bottom Labels (A, B, C)
        label_texts_bottom = ["A", "B", "C"]
        for i, point in enumerate(bottom_points):
            # Shift bottom labels down slightly
            lbl = create_label(label_texts_bottom[i], point, y_offset=-0.2)
            labels.add(lbl)
            
        # Top Labels (D, E, F)
        label_texts_top = ["D", "E", "F"]
        for i, point in enumerate(top_points):
            # Shift top labels up slightly
            lbl = create_label(label_texts_top[i], point, y_offset=0.2)
            labels.add(lbl)
            
        self.play(Write(labels), run_time=1)
        self.wait(1)
        
        # 8. Split Logic
        # Connect BD and CD to identify the pyramid D-ABC
        
        # IMPORTANT: The prism is at ORIGIN.
        # The vertices A_pt, B_pt etc. are defined as local coordinates relative to center.
        # Since prism is at ORIGIN, its vertices in world space MATCH A_pt, B_pt etc.
        # So we can use A_pt, B_pt directly for lines and new polygons.
        
        A_pt, B_pt, C_pt = bottom_points[0], bottom_points[1], bottom_points[2]
        D_pt, E_pt, F_pt = top_points[0], top_points[1], top_points[2]
        
        # Draw lines BD and CD to show the cut
        # Using vertex coordinates directly
        line_bd = Line(B_pt, D_pt, color=YELLOW, stroke_width=3)
        line_cd = Line(C_pt, D_pt, color=YELLOW, stroke_width=3)
        
        self.play(Create(line_bd), Create(line_cd), run_time=1)
        self.wait(0.5)
        
        # Construct Piece 1: Pyramid D-ABC
        # Faces: ABC (base), ABD, ACD, BCD (cut face)
        piece1 = VGroup()
        # Face ABC (Bottom base of prism)
        p1_abc = Polygon(A_pt, B_pt, C_pt, color=BLUE, fill_opacity=0.5, fill_color=BLUE_D, stroke_width=1)
        # Face ABD (Side face part)
        p1_abd = Polygon(A_pt, B_pt, D_pt, color=BLUE, fill_opacity=0.5, fill_color=BLUE_E, stroke_width=1)
        # Face ACD (Side face part)
        p1_acd = Polygon(A_pt, C_pt, D_pt, color=BLUE, fill_opacity=0.5, fill_color=BLUE_E, stroke_width=1)
        # Face BCD (Internal cut)
        p1_bcd = Polygon(B_pt, C_pt, D_pt, color=YELLOW, fill_opacity=0.3, fill_color=YELLOW_E, stroke_width=1)
        
        piece1.add(p1_abc, p1_abd, p1_acd, p1_bcd)
        
        # Construct Piece 2: Remaining Geometry D-BCFE
        # Vertices: B, C, D, E, F
        # Faces: DEF (Top), BCFE (Side rect), BDE (Side triangle), CDF (Side triangle), BCD (Internal cut)
        piece2 = VGroup()
        # Face DEF (Top base of prism)
        p2_def = Polygon(D_pt, E_pt, F_pt, color=BLUE, fill_opacity=0.5, fill_color=BLUE_D, stroke_width=1)
        # Face BCFE (Side rectangular face of prism)
        p2_bcfe = Polygon(B_pt, C_pt, F_pt, E_pt, color=BLUE, fill_opacity=0.5, fill_color=BLUE_E, stroke_width=1)
        # Face BDE (Remaining part of side ABED)
        p2_bde = Polygon(B_pt, D_pt, E_pt, color=BLUE, fill_opacity=0.5, fill_color=BLUE_E, stroke_width=1)
        # Face CDF (Remaining part of side CADF)
        p2_cdf = Polygon(C_pt, D_pt, F_pt, color=BLUE, fill_opacity=0.5, fill_color=BLUE_E, stroke_width=1)
        # Face BCD (Internal cut, same as piece1 but belonging to piece2)
        p2_bcd = Polygon(B_pt, C_pt, D_pt, color=YELLOW, fill_opacity=0.3, fill_color=YELLOW_E, stroke_width=1)
        
        piece2.add(p2_def, p2_bcfe, p2_bde, p2_cdf, p2_bcd)
        
        # Swap prism with pieces
        self.remove(prism_group, line_bd, line_cd)
        self.add(piece1, piece2)
        
        # Animate separation
        # Move piece1 right. 
        # Label A (index 0) fades out. Labels B-F stay with piece2.
        
        label_a = labels[0]
        labels_remaining = VGroup(*labels[1:]) # B, C, D, E, F
        
        # Move piece1
        self.play(
            piece1.animate.shift(RIGHT * 3),
            FadeOut(label_a),
            run_time=2
        )
        self.wait(1)
        
        # Rotate remaining geometry (piece2 + labels) 180 deg CCW
        # Axis: UP. Center: ORIGIN.
        
        rotate_group = VGroup(piece2, labels_remaining)
        
        self.play(
            Rotate(rotate_group, angle=PI/4, axis=UP),
            run_time=2
        )
        
        self.wait(1)
        
        # 9. Second Split (Next step)
        # Connect AC. Identify second pyramid.
        # Current geometry: piece2 (D-BCFE)
        # Vertices involved: B, C, D, E, F
        # Wait, user says "Connect AC". But A is gone with piece1.
        # User might mean vertices on the CURRENT geometry that correspond to the positions.
        # Or maybe user meant a different connection?
        # "Connect AC" implies A is still relevant? Or maybe E-something?
        # Let's look at the remaining vertices: B, C, D, E, F.
        # Maybe user meant EC? Or maybe A refers to a position?
        # The user said: "Connect AC, then separate a pyramid to the left."
        # If A is gone, maybe he means the vertex that WAS A? No, A is moved away.
        # Let's assume the user means "Connect E to C" (which corresponds to diagonal on the other side)
        # OR maybe the user implies we are cutting from the remaining prism part.
        
        # Let's trace the vertices of piece2:
        # Top: D, E, F
        # Bottom Edge: B-C
        # Side faces: BCFE, BDE, CDF, BCD (internal)
        
        # To get a pyramid "like before", we probably want E-BCF? Or E-BCD?
        # If we connect E to C (diagonal of BCFE rect face) and E to B?
        # Note: BCFE is a rectangular face.
        # If we cut a pyramid E-BCF (Base BCF, Peak E? No E is on plane BCFE)
        # Wait, BCFE is a side face.
        # The solid is D-BCFE.
        # If we cut pyramid E-BCD?
        # Vertices: E (top), B, C, D.
        # Faces: EBC (on side BCFE?), EBD (side), ECD (side?), BCD (internal).
        # This forms a pyramid! E-BCD.
        # This leaves geometry D-CEF? Or F-CDE?
        
        # User said "Connect AC". 
        # In the original prism ABC-DEF:
        # A, B, C are bottom. D, E, F are top.
        # First cut was along planes passing through BD and CD. Removed D-ABC.
        # Remaining is D-BCFE.
        # If user says "Connect AC", but A is gone.
        # Maybe he means "Connect EC"? (E is above B, F is above C... wait)
        # A=0, B=1, C=2. D=0, E=1, F=2 (indices)
        # A is under D. B is under E. C is under F.
        # Prism vertical edges: AD, BE, CF.
        
        # First cut: D-ABC. Connected D to B, D to C.
        # Remaining: D-BCFE.
        # Structure: Top DEF. Side BCFE. 
        # Diagonals: We have D-B and D-C edges now.
        
        # If we want to cut another pyramid, E-ABC is impossible (A gone).
        # Maybe E-CDF? Or E-BCD?
        # If we want to replicate the pattern "Pyramid with peak on one base and base on other face".
        # Maybe the user meant "Connect EC"?
        # Let's assume user meant "Connect EC" (diagonal of BCFE).
        # And maybe "Connect EB"?
        # If we connect E to C. We already have E-B (vertical edge? No, B is under E).
        # So BE is an edge.
        # If we connect E to C, we form triangle EBC on the face BCFE.
        # Then we have pyramid E-BCD? (Base BCD is the yellow face).
        # Or E-CDF?
        
        # Let's look at the rotation.
        # We rotated PI/4.
        # So the coordinates are rotated.
        # We must work with the objects in the rotated group, OR transform the coordinates.
        # BUT: It's easier to just operate on the rotated group? No, Manim logic usually requires defining new objects or transforming.
        # If we add lines to `rotate_group` before rotation, they rotate with it.
        # But we need to add them NOW (after rotation).
        # So we need the CURRENT coordinates of the vertices.
        
        # Strategy:
        # 1. Get current coordinates of B, C, D, E, F after rotation.
        # 2. Draw line EC (User said AC, but A is gone. I bet he means EC or similar. Let's check context. 
        #    "Connect AC" -> Maybe he mistyped EC? Or maybe he means the other diagonal of the rectangular face?
        #    Face BCFE is the rectangle. Diagonals are BF and CE.
        #    If he says AC, maybe he means "Connect to C". A is usually associated with D.
        #    Let's try to connect **E to C**. This makes sense as a diagonal.
        #    Wait, user said "Connect AC". 
        #    Maybe he means "Connect A'C'" where A' is the new label for something?
        #    Labels are B, C, D, E, F.
        #    If he really means A, maybe he thinks A is still there?
        #    But I removed A.
        #    "Like before" -> First cut was D-ABC.
        #    Maybe next cut is E-ABD? No A.
        #    Maybe E-BCD? (Pyramid with peak E, base BCD).
        #    BCD is the yellow cut face.
        #    If we cut E-BCD, the remaining is E-CDF + ...
        
        # Let's assume the user wants to cut the pyramid **E-BCD**.
        # To do this, we need to show the cut lines.
        # D-B and D-C are already edges of the geometry (yellow lines are on the face BCD).
        # We need to connect E to C? (Line EC).
        # And E to D? (Line ED is top edge).
        # And E to B? (Line EB is vertical edge).
        # So faces of E-BCD would be: EBD (side), ECD (new cut?), EBC (side), BCD (existing).
        # Wait, if we cut E-BCD, the internal face is ECD?
        # Let's check connectivity.
        # BCD is a face.
        # E is a vertex.
        # We want pyramid E-BCD.
        # Faces: 
        # 1. BCD (Existing yellow face).
        # 2. EBD (Face on the side ABED... wait, ABED is gone? No, ABED was split. 
        #    Piece1 had ABD. Piece2 had BDE. So BDE is a face of piece2. Yes.
        # 3. EBC (Face on side BCFE... BCFE is a rectangle. EBC is half of it. So we need to cut BCFE along EC).
        # 4. ECD (Internal cut? Or face on side CADF? No, CADF was split.
        #    Piece1 had ACD. Piece2 had CDF. So CDF is a face of piece2.
        #    Is ECD a face? No, E and C are not connected in CDF. C-D-F are connected. E is separate.
        #    So ECD would be a NEW internal cut.
        
        # So if we cut E-BCD, we need to cut along EC (on face BCFE) and ECD (internal).
        # This seems complex.
        
        # Alternative: Cut pyramid **C-DEF**?
        # Base DEF (top). Peak C (bottom).
        # Faces: DEF (top). CDE (cut?), CEF (cut?), CDF (existing side).
        # This looks like the "symmetric" cut to the first one (D-ABC).
        # First cut: Peak D (top), Base ABC (bottom).
        # Second cut: Peak C (bottom), Base DEF (top).
        # Or Peak F?
        # Let's look at the remaining solid D-BCFE.
        # It's a pyramid with square base BCFE and peak D? No.
        # It has top DEF and bottom point... no, bottom is BC.
        # It's a "wedge" or partial prism.
        
        # "Connect AC" -> I will assume he meant **EC**. (E is top-middle, C is bottom-right).
        # Let's implement drawing line EC.
        # And then separating the pyramid formed by **E-BCD**? Or **C-DEF**?
        # If user says "Connect AC" and "Separate a pyramid to the left".
        # If I use C-DEF, the pyramid is C-DEF.
        # Connect C to E (on face BCFE).
        # Connect C to D (already connected in face CDF).
        # Connect C to F (already connected in face CDF).
        # So we just need line **CE**.
        # This matches "Connect AC" (typo for EC?) and "Like before".
        # And the pyramid C-DEF is a nice chunk.
        # Let's try this.
        
        # Steps:
        # 1. Calculate current positions of C and E (taking rotation into account).
        #    Actually, we can just apply the rotation to the original points!
        #    The `rotate_group` was rotated by PI/4 around UP.
        #    So we can compute new coordinates for ALL points.
        
        # Rotation matrix for PI/4 around Z (which is UP in Manim? No, UP is Y in 2D, Z in 3D scene... wait)
        # In ThreeDScene, UP is usually Z axis [0,0,1].
        # Let's check: `direction=UP` in Cone means axis is Z?
        # Manim's UP is [0, 1, 0].
        # In ThreeDScene, the camera is usually set up such that Z is "up" visually?
        # `self.set_camera_orientation(phi=-15 * DEGREES, theta=-90 * DEGREES)`
        # Standard 3D: Z is height.
        # Let's check Cone direction. `direction=UP` usually aligns with Y axis in 2D.
        # But in 3D, we usually treat Z as height.
        # Let's assume UP is [0, 1, 0] and we rotated around Y axis.
        # Wait, the Prism was defined with y_level. `[x, y_level, z]`.
        # So Y is the vertical axis.
        # Yes, UP is [0, 1, 0].
        # So rotation around UP is rotation in XZ plane.
        
        # Calculate rotated points
        angle = PI/4
        R = np.array([
            [np.cos(angle), 0, np.sin(angle)],
            [0, 1, 0],
            [-np.sin(angle), 0, np.cos(angle)]
        ])
        
        # Helper to rotate point
        def rotate_point(p):
            return np.dot(R, p)
            
        # Update points
        # Note: piece2 and labels were rotated.
        # So their current visual positions match `rotate_point(original_p)`.
        
        # Vertices of interest: C, E, F, D, B.
        # C_new = rotate_point(C_pt)
        # E_new = rotate_point(E_pt)
        # D_new = rotate_point(D_pt)
        # F_new = rotate_point(F_pt)
        # B_new = rotate_point(B_pt)
        
        # User request: "Connect AC".
        # Given A is gone, and C is bottom-right, E is top-middle.
        # Visual AC might mean diagonal on the BCFE face?
        # Let's assume **EC**.
        
        # Calculate rotated points first
        # We need actual current positions of vertices B, C, D, E, F from piece2
        # piece2[0] is p2_def (D, E, F)
        vertices_def = piece2[0].get_vertices()
        D_curr = vertices_def[0]
        E_curr = vertices_def[1]
        F_curr = vertices_def[2]
        
        # piece2[1] is p2_bcfe (B, C, F, E)
        vertices_bcfe = piece2[1].get_vertices()
        B_curr = vertices_bcfe[0]
        C_curr = vertices_bcfe[1]
        
        # Helper to rotate point removed as we fetch from geometry
        
        line_ce = Line(C_curr, E_curr, color=YELLOW, stroke_width=3)
        self.play(Create(line_ce), run_time=1)
        self.wait(0.5)
        
        # Separate Pyramid C-DEF ?
        # Peak: C. Base: DEF.
        # Faces: 
        # 1. DEF (Top blue face).
        # 2. CDF (Side face, existing).
        # 3. CEF (Side face, need to cut BCFE along CE).
        # 4. CDE (Internal cut? Need to check if C, D, E form a plane).
        #    C, D, E. 
        #    D is top-left. E is top-mid. C is bottom-right.
        #    Yes, they form a triangle through the volume.
        
        # This creates pyramid C-DEF.
        # Remaining geometry: C-B-E-D ?
        # Vertices: B, C, D, E.
        # Faces: BDE (existing side), BCE (rest of BCFE), BCD (yellow face), CDE (yellow cut).
        # This is a tetrahedron (pyramid)!
        # So we split the remaining D-BCFE into C-DEF and B-CDE.
        
        # Let's construct these pieces.
        # Piece 3: Pyramid C-DEF (to be moved LEFT).
        # Piece 4: Remaining Tetrahedron B-CDE (stays).
        
        # Piece 3 (Pyramid C-DEF)
        # Vertices: C, D, E, F
        # Faces:
        # p3_def: Polygon(D, E, F) (Top)
        # p3_cdf: Polygon(C, D, F) (Side)
        # p3_cef: Polygon(C, E, F) (Part of BCFE)
        # p3_cde: Polygon(C, D, E) (Internal cut)
        
        p3_def = Polygon(D_curr, E_curr, F_curr, color=BLUE, fill_opacity=0.5, fill_color=BLUE_D, stroke_width=1)
        p3_cdf = Polygon(C_curr, D_curr, F_curr, color=BLUE, fill_opacity=0.5, fill_color=BLUE_E, stroke_width=1)
        p3_cef = Polygon(C_curr, E_curr, F_curr, color=BLUE, fill_opacity=0.5, fill_color=BLUE_E, stroke_width=1)
        p3_cde = Polygon(C_curr, D_curr, E_curr, color=YELLOW, fill_opacity=0.3, fill_color=YELLOW_E, stroke_width=1)
        
        piece3 = VGroup(p3_def, p3_cdf, p3_cef, p3_cde)
        
        # Piece 4 (Tetrahedron B-CDE)
        # Vertices: B, C, D, E
        # Faces:
        # p4_bde: Polygon(B, D, E) (Side)
        # p4_bce: Polygon(B, C, E) (Part of BCFE)
        # p4_bcd: Polygon(B, C, D) (Yellow face from first cut)
        # p4_cde: Polygon(C, D, E) (Internal cut, same as p3_cde)
        
        # Need B_curr and D_curr (already calculated)
        
        p4_bde = Polygon(B_curr, D_curr, E_curr, color=BLUE, fill_opacity=0.5, fill_color=BLUE_E, stroke_width=1)
        p4_bce = Polygon(B_curr, C_curr, E_curr, color=BLUE, fill_opacity=0.5, fill_color=BLUE_E, stroke_width=1)
        p4_bcd = Polygon(B_curr, C_curr, D_curr, color=YELLOW, fill_opacity=0.3, fill_color=YELLOW_E, stroke_width=1)
        p4_cde = Polygon(C_curr, D_curr, E_curr, color=YELLOW, fill_opacity=0.3, fill_color=YELLOW_E, stroke_width=1)
        
        piece4 = VGroup(p4_bde, p4_bce, p4_bcd, p4_cde)
        
        # Swap piece2 with piece3 and piece4
        self.remove(piece2, line_ce) # Remove old group and line
        # Note: piece2 was in rotate_group. 
        # We should probably remove rotate_group?
        # rotate_group contains piece2 and labels_remaining.
        # We want to keep labels.
        # Let's remove piece2 from scene (it's inside rotate_group).
        # Actually, best to just remove piece2 and add piece3, piece4.
        # And ensure labels are still there.
        # Labels are separate mobjects in rotate_group.
        
        self.add(piece3, piece4)
        
        # Animate separation
        # Move piece3 (Pyramid C-DEF) to the LEFT.
        # Label F is on piece3 (vertex F). 
        # Label C, D, E are shared?
        # C is peak of piece3 and base of piece4.
        # D is base of piece3 and base of piece4.
        # E is base of piece3 and base of piece4.
        # F is ONLY on piece3.
        # B is ONLY on piece4.
        # So Label F should go with piece3?
        # User said: "Letters follow... Split pyramid doesn't take letters" (from previous turn).
        # "分割出去的三棱锥不用带走字母了，字母始终保持在三棱柱上"
        # So piece3 moves LEFT WITHOUT LABELS.
        # Label F should fade out? Or stay floating?
        # "字母始终保持在三棱柱上" -> implied remaining main body.
        # But piece3 is C-DEF. Piece4 is B-CDE.
        # Which is the "main body"? 
        # Usually the one that stays.
        # So piece4 (B-CDE) is the remaining one.
        # So labels B, C, D, E stay with piece4.
        # Label F is part of piece3. 
        # Should F fade out?
        # Previous logic: "Label A fades out".
        # So Label F should fade out.
        
        label_f = labels_remaining[4] # labels_remaining indices: 0=B, 1=C, 2=D, 3=E, 4=F
        # Wait, indices:
        # labels was A, B, C, D, E, F.
        # labels_remaining = labels[1:] -> B, C, D, E, F.
        # So index 0=B, 1=C, 2=D, 3=E, 4=F.
        
        self.play(
            piece3.animate.shift(LEFT * 3),
            FadeOut(label_f),
            run_time=2
        )
        self.wait(2)
        
        # Inserted Logic: Emphasize Face 1/9 and Heights (Moved from end)
        # At this point (approx 34s + 2s = 36s), we have piece1 (Right), piece3 (Left).
        # We want to emphasize their bases and heights.
        # Duration: 4 seconds. Flash once every second (0.5s ON, 0.5s OFF).
        
        # Helper to get apex and height line (Moved up)
        def get_height_line(pyramid, base_index):
            base_poly = pyramid[base_index]
            base_vertices = base_poly.get_vertices()
            
            # Find Apex (vertex in pyramid but not in base)
            all_points = []
            for face in pyramid:
                if isinstance(face, Polygon):
                    all_points.extend(face.get_vertices())
            
            unique_points = []
            for p in all_points:
                is_unique = True
                for up in unique_points:
                    if np.linalg.norm(p - up) < 0.01:
                        is_unique = False
                        break
                if is_unique:
                    unique_points.append(p)
            
            apex = None
            for p in unique_points:
                is_in_base = False
                for bp in base_vertices:
                    if np.linalg.norm(p - bp) < 0.01:
                        is_in_base = True
                        break
                if not is_in_base:
                    apex = p
                    break
            
            if apex is None:
                return None
            
            p0, p1, p2 = base_vertices[0], base_vertices[1], base_vertices[2]
            v1 = p1 - p0
            v2 = p2 - p0
            normal = np.cross(v1, v2)
            if np.linalg.norm(normal) == 0:
                return None
            
            vec_to_apex = apex - p0
            dist_vec = (np.dot(vec_to_apex, normal) / np.dot(normal, normal)) * normal
            proj_point = apex - dist_vec
            
            return DashedLine(apex, proj_point, color=WHITE, stroke_width=3)

        # Left Pyramid (piece3) on Face 1 (index 0)
        h_left = get_height_line(piece3, 0)
        
        # Right Pyramid (piece1) on Face 9 (index 0)
        h_right = get_height_line(piece1, 0)
        
        # Set emphasis style
        h_left.set_color(RED).set_stroke(width=8)
        h_right.set_color(RED).set_stroke(width=8)
        
        # Flash Loop (4 times, 1s each)
        for _ in range(4):
            self.play(
                piece3[0].animate.set_color(RED).set_fill(RED, opacity=1.0).set_stroke(width=6),
                piece1[0].animate.set_color(RED).set_fill(RED, opacity=1.0).set_stroke(width=6),
                FadeIn(h_left),
                FadeIn(h_right),
                run_time=0.5
            )
            self.play(
                piece3[0].animate.set_color(BLUE).set_fill(BLUE_D, opacity=0.5).set_stroke(width=1),
                piece1[0].animate.set_color(BLUE).set_fill(BLUE_D, opacity=0.5).set_stroke(width=1),
                FadeOut(h_left),
                FadeOut(h_right),
                run_time=0.5
            )
            
        self.remove(h_left, h_right)
        
        
        # 11. Restore Colors (CANCELLED by user request)
        # "之前说了...现在取消那个操作，不用把切面颜色变回蓝色。"
        # So we skip this step and keep cut faces YELLOW.
        
        self.wait(2)

        # 12. Label Faces (REMOVED by user request)
        # "好，现在去掉动画过程中坐标系显示还有面中央的数字"
        
        # 13. Show Spherical Coordinate System (REMOVED by user request)
        
        # 14. Adjust Camera Angle
        # Change phi to 10 degrees (Top-down view)
        self.move_camera(phi=-60 * DEGREES,theta=-70 * DEGREES,gamma=40 * DEGREES,run_time=2)
        self.wait(1)
        
        # 15. Reassemble Left Pyramid (piece3)
        # Move piece3 back to original position (RIGHT * 3)
        
        self.play(
            piece3.animate.shift(RIGHT * 3),
            run_time=2
        )
        self.wait(1)
        
        # 16. Highlight Face 3 and Face 6 (CANCELLED by user request)
        # "取消之前面3和面6的高亮"
        
        # 17. Draw Perpendicular in Face 1 (piece3[0])
        # Face 1 is p3_def (Vertices: D, E, F)
        # Face 3 is p3_cef (Vertices: C, E, F)
        # Common edge is EF.
        # Draw perpendicular from D to EF in plane DEF.
        
        # Get coordinates (use current ones after move back)
        # Since piece3 moved back, D_curr, E_curr, F_curr are valid again
        
        # D_curr, E_curr, F_curr were defined earlier.
        
        # Vector EF
        vec_ef = F_curr - E_curr
        # Vector ED
        vec_ed = D_curr - E_curr
        
        # Project ED onto EF
        # proj = (ED . EF / |EF|^2) * EF
        denom = np.dot(vec_ef, vec_ef)
        if denom == 0:
            h_point = E_curr # Should not happen
        else:
            scalar = np.dot(vec_ed, vec_ef) / denom
            h_point = E_curr + scalar * vec_ef
            
        perp_line = DashedLine(D_curr, h_point, color=WHITE, stroke_width=4)
        
        self.play(Create(perp_line), run_time=1)
        self.wait(1)
        
        # 18. Clone Height and Face 3 Edges, then Move Back
        # "复制一条高和面三的三条边留在原地，然后左侧三棱锥分离回上一个位置。"
        
        # Face 3 is p3_cef (Vertices C, E, F).
        # Vertices C, E, F are currently at C_curr, E_curr, F_curr (since piece3 is at "assembled" position)
        
        # Create copies of Face 3 edges (Dashed, White)
        edge_ce = DashedLine(C_curr, E_curr, color=WHITE, stroke_width=3)
        edge_ef = DashedLine(E_curr, F_curr, color=WHITE, stroke_width=3)
        edge_cf = DashedLine(C_curr, F_curr, color=WHITE, stroke_width=3)
        
        # Copy of perpendicular line
        perp_copy = perp_line.copy().set_color(WHITE)
        
        ghost_geometry = VGroup(edge_ce, edge_ef, edge_cf, perp_copy)
        self.add(ghost_geometry)
        
        # Move piece3 back to left (shift LEFT * 3)
        # Let's group perp_line with piece3 so it moves back.
        
        piece3_group = VGroup(piece3, perp_line)
        
        self.play(
            piece3_group.animate.shift(LEFT * 3),
            run_time=2
        )
        self.wait(2)
        self.move_camera(phi=-15 * DEGREES,theta=-90 * DEGREES,gamma=0 * DEGREES,run_time=2)
        self.wait(1)
        
        # 18.5. Emphasize Bases and Heights (Left & Middle)
        # "还要强调一下左侧三棱锥和中间三棱锥对应的底与高"
        # Base Left: Face 3 -> piece3[2] (p3_cef)
        # Base Middle: Face 6 -> piece4[1] (p4_bce)
        # Height Left: perp_line (in piece3_group)
        # Height Middle: perp_copy (ghost_geometry[3])
        
        # Flash Bases and Heights RED -> Original (2x)
        # "镜头回正后修改虚线强调颜色为红色，强调频率与底面同步。强调完成后去掉所有的虚线。"
        
        for _ in range(2):
            self.play(
                piece3[2].animate.set_color(RED).set_opacity(0.8),
                piece4[1].animate.set_color(RED).set_opacity(0.8),
                perp_line.animate.set_color(RED),
                ghost_geometry[3].animate.set_color(RED),
                run_time=0.5
            )
            self.play(
                piece3[2].animate.set_color(BLUE).set_fill(BLUE_E, opacity=0.5),
                piece4[1].animate.set_color(BLUE).set_fill(BLUE_E, opacity=0.5),
                perp_line.animate.set_color(WHITE),
                ghost_geometry[3].animate.set_color(WHITE),
                run_time=0.5
            )
            
        self.wait(1)
        
        # Remove all dashed lines
        self.remove(perp_line, ghost_geometry)
        self.wait(1)
        
        self.move_camera(phi=-15 * DEGREES,theta=-90 * DEGREES,gamma=0 * DEGREES,run_time=2)
        self.wait(1)