---
name: manim-scene-splitter
description: >
  Split a single long Manim Scene class into multiple independent, smaller Scene
  classes whose rendered videos concatenate seamlessly into the original.
  Use this skill whenever the user asks to: split / divide / cut / break up / segment
  a Manim animation into separate scenes; refactor a monolithic Manim construct()
  method; create independently renderable sub-scenes from one long animation;
  or do "video-level editing" of a Manim source file. Also trigger when the user
  uploads a .py file containing a single large Manim Scene and asks for it to be
  modularized, shortened per-scene, or made easier to iterate on.
---

# Manim Scene Splitter

Split one monolithic `construct()` into N independent Scene classes that render
the exact same video when concatenated.

---

## Table of Contents

1. [Core Idea & Why It's Hard](#1-core-idea)
2. [Full Workflow Overview](#2-workflow)
3. [Phase A — Read & Annotate](#3-phase-a)
4. [Phase B — Choose Cut Points](#4-phase-b)
5. [Phase C — State Snapshot at Each Boundary](#5-phase-c)
6. [Phase D — Write Each Scene Class](#6-phase-d)
7. [Phase E — Extract Shared Code](#7-phase-e)
8. [Phase F — Verify](#8-phase-f)
9. [Technique Catalog (reference)](#9-technique-catalog)
10. [Common Pitfalls & How to Fix Them](#10-pitfalls)
11. [Worked Micro-Example](#11-micro-example)

---

## 1. Core Idea & Why It's Hard <a id="1-core-idea"></a>

Manim builds every frame from an in-memory scene graph. There is no "save/load
checkpoint" API. When you split one `construct()` into two Scene classes, Scene 2
starts with a **blank canvas**. You must manually reconstruct the exact visual
state that existed at the moment Scene 1 ended — every mobject, every position,
every color, every transform alias — using `self.add()` (no animation), before
Scene 2 plays its own animations.

The three hard sub-problems are:

1. **Choosing where to cut** — not every line is a safe boundary.
2. **Tracking cumulative state** — a mobject's final position may result from a
   chain of `.animate.shift()`, `.scale()`, `Transform()`, etc., spread across
   hundreds of lines.
3. **Replaying that state** — rebuilding it with zero visual difference.

---

## 2. Full Workflow Overview <a id="2-workflow"></a>

```
Read entire file
       │
       ▼
Annotate: list every self.play / self.add / self.wait / self.remove
       │
       ▼
Identify logical "acts" in the animation story
       │
       ▼
Pick cut points between acts (prefer after self.wait / FadeOut)
       │
       ▼
For each cut point, snapshot: what mobjects are on-screen,
  where are they, what do they look like?
       │
       ▼
Write Scene classes:
  - Scene K begins with self.add(…snapshot…)
  - Scene K plays the animations from its act
       │
       ▼
Extract shared helpers / constants to module level
       │
       ▼
Syntax-check → (if possible) render & diff
```

Follow this workflow **in order**. Do NOT start writing code until you have
completed the annotation and snapshot steps. Skipping ahead is the #1 cause of
errors.

---

## 3. Phase A — Read & Annotate <a id="3-phase-a"></a>

### Step A1: Read the entire file

Read every line. Do not skim. For files over ~400 lines, read in chunks of
200–300 lines. After each chunk, write a brief summary of what happened.

### Step A2: Build an animation timeline

Create a mental (or literal) ordered list:

```
Line  75: play  Write(numerator[0])           # numerator white part appears
Line  79: play  Write(numerator[1])           # blue n appears
Line  89: play  TransformFromCopy × N, Create(rect)  # denominator n's + rect
Line  93: play  Write(denom_others)           # plus signs
Line  97: play  Create(fraction_line), Write(equals_sign), Write(answer)
Line 104: wait  3s                            # ← good cut point candidate
Line 126: play  bar growth + FadeOuts         # new visual phase begins
  …
```

This timeline is your primary planning tool. Every subsequent decision
references it.

### Step A3: Track mobject lifecycles

For each significant mobject (or group), note:
- **Born** — which `play` or `self.add` creates it?
- **Mutated** — which `play` calls move / transform / recolor it?
- **Died** — which `FadeOut` / `self.remove` removes it?
- **Alive at end?** — is it still on screen when `construct()` returns?

A mobject that is born in one act and dies in the same act is easy — it lives
entirely inside one scene. A mobject that is born in act 1 and still alive in
act 3 is harder — scenes 2 and 3 must reconstruct it.

---

## 4. Phase B — Choose Cut Points <a id="4-phase-b"></a>

### Golden rules for cut selection

| Prefer cutting here | Avoid cutting here |
|---|---|
| After `self.wait(≥1)` | In the middle of a `LaggedStart` |
| After `FadeOut` of many objects | Between two `play`s with shared mobjects |
| At a **narrative transition** (new topic) | While a `ValueTracker` + `always_redraw` is active |
| After a major position rearrangement | Right after `self.add` (the add may be setup for the next play) |

### Practical heuristics

1. **Look for blank-slate moments**: if the code does `FadeOut(everything)` or
   `self.clear()`, that's a nearly free cut.
2. **Look for `self.wait(≥2)`**: a long wait usually separates logical segments.
3. **Fewer live mobjects = easier reconstruction**: count how many objects are
   on-screen at each candidate point. Pick the point with the fewest.
4. **Aim for 5–10 scenes** for a 500–1500 line file. Fewer than 3 is too coarse
   to be useful; more than 15 creates excessive reconstruction overhead.
5. **Never cut inside a loop** that builds state across iterations (e.g., a
   scrolling-list loop where `current_rows` is mutated). Either put the entire
   loop in one scene, or cut between separate loops.

### When you must cut inside complex state

Sometimes you have no clean boundary. In that case:
- Put the "hard" section entirely within one scene.
- Cut before and after it, even if those scenes are slightly unbalanced in length.
- An unbalanced split that works is better than a balanced split that breaks.

---

## 5. Phase C — State Snapshot at Each Boundary <a id="5-phase-c"></a>

This is the **most critical phase**. For each cut point, produce a written
inventory:

```
=== Boundary after Scene 2, before Scene 3 ===
On-screen mobjects:
  1. numerator       — at position UP*2.5 + UP*0.6 (two successive shifts)
  2. exps[0..4]      — "2" labels at numerator digit corners, then shifted UP*0.6
  3. (nothing else — bars faded out, denominator faded out)
Background color: #16161d
```

### How to compute a mobject's final position

Trace the code **forward** from the mobject's creation, collecting every
mutation. There are three kinds:

| Mutation kind | Example code | Effect |
|---|---|---|
| **Instant positioning** | `.move_to(X)`, `.next_to(Y, DOWN)`, `.shift(V)` | Sets or offsets position; only the last one before `self.add`/`self.play` matters unless chained |
| **Animated positioning** | `.animate.shift(UP*0.6)`, `.animate.move_to(X)` | Applies the transform when `play` finishes |
| **Transform** | `Transform(A, B)` | A now *looks* like B (position, shape, color) but A is still the scene-graph identity |
| **Group transform** | `group.animate.scale(0.8).to_edge(UP, buff=0.5)` | Every child is affected |

**Reconstruction rule**: replay the *same sequence of positioning calls* on a
freshly constructed copy, then `self.add()` it. Don't try to compute a single
final coordinate — replay the chain. This avoids floating-point surprises and
accounts for relative positioning (`.next_to`).

### Special case: `Transform(A, B)` identity

After `self.play(Transform(A, B))`:
- `A` is still in the scene graph (not `B`).
- `A` now **looks like** `B` (same shape, position, color).
- If later code does `A.animate.shift(…)`, it moves the thing that looks like B.

**For reconstruction**: build a fresh mobject that looks like B, position it
where B would be, and `self.add()` it. Name it whatever the subsequent code
expects to reference.

### Special case: `TransformFromCopy(A, B)`

After play:
- `A` is unchanged and still on screen.
- `B` is now on screen as a separate mobject.

For reconstruction: add both `A` (in its current state) and `B`.

### Special case: `Group(*self.mobjects)`

If the original code does `top_group = Group(*self.mobjects)` and then
animates the group (e.g., `.scale(0.8).to_edge(UP)`), the reconstruction must:
1. Build every individual mobject and `self.add()` them.
2. Collect them into the same Group.
3. Apply the group transform (without animation) before adding to the scene.

This is the most error-prone pattern. See Section 10 (Pitfalls) for details.

---

## 6. Phase D — Write Each Scene Class <a id="6-phase-d"></a>

### Template

```python
class SceneK_DescriptiveName(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── Reconstruct end state of Scene K-1 ──
        #    (no animations here — only build + self.add)
        obj_a = build_object_a()          # helper function
        obj_a.move_to(…)                  # replay position chain
        obj_a.shift(…)

        obj_b = MathTex(…).scale(0.8)
        obj_b.next_to(obj_a, RIGHT)

        self.add(obj_a, obj_b)

        # ── Scene K's own animations ──
        self.play(…)
        self.wait(…)
```

### Rules

1. **Reconstruction block first, animations second.** Never interleave.
2. **Use `self.add()`, never `self.play()`**, for reconstruction. Any `Write`,
   `FadeIn`, `Create` would produce visible animation.
3. **Background color**: set `self.camera.background_color` to the same value
   in every scene. Manim's default is black; if the original used a custom
   color, each scene must repeat it.
4. **Match variable names**: if Scene K's animation code references `numerator`,
   the reconstruction must bind that name to the reconstructed object. Don't
   rename.
5. **One scene = one class**. Don't try to use `Scene.next_section()` — that
   doesn't create independent render units.
6. **Don't reconstruct objects that are off-screen.** If an object was
   `FadeOut`'d or `self.remove()`'d before the cut, skip it — unless later code
   in this scene references it (e.g., reads its position). In that case,
   reconstruct it but don't `self.add()` it (just create it in Python).

### How much reconstruction is "too much"?

If you need more than ~80 lines of reconstruction to set up a scene, consider
moving the cut point. The reconstruction block should typically be 20–60 lines.

---

## 7. Phase E — Extract Shared Code <a id="7-phase-e"></a>

After writing all scenes, you will notice duplication — especially in
reconstruction blocks. Refactor:

### What to extract

| Thing | Extract as |
|---|---|
| Background color, layout constants | Module-level constants |
| Object builders used in multiple scenes | Module-level functions (`def build_fraction(): …`) |
| Graph/chart generators | Module-level functions |
| Row/label builders | Module-level functions |
| Position calculations | Module-level functions or constants |

### What NOT to extract

- `self.play()` calls — these belong in the scene.
- Anything that reads `self.mobjects` — can't run outside a Scene.
- Stateful logic that depends on animation side-effects.

### Naming convention

```python
# Constants
BG_COLOR = "#16161d"
LEFT_ALIGN_X = -4.0

# Builder functions — return mobjects, no side effects
def build_base_fraction():
    """Build and position the fraction objects. Returns a tuple of mobjects."""
    …
    return (numerator, denominator, fraction_line, …)
```

The builder functions must be **pure**: given the same inputs, they produce
identically-positioned mobjects every time. Never reference `self` or global
mutable state.

---

## 8. Phase F — Verify <a id="8-phase-f"></a>

### Minimum check: syntax parse

```python
python3 -c "import ast; ast.parse(open('split.py').read()); print('OK')"
```

### Ideal check: render and compare

If Manim is installed:
```bash
# Render each scene at low quality
for scene in Scene1_X Scene2_Y Scene3_Z; do
  manim -ql split.py $scene
done

# Concatenate with ffmpeg
ffmpeg -f concat -safe 0 -i <(for f in media/videos/split/480p15/*.mp4; do echo "file '$f'"; done) -c copy concat.mp4

# Render original
manim -ql original.py OriginalScene

# Visual diff: play side-by-side or subtract frames
```

### What to look for in diffs

- **Jump at cut point**: an object visibly teleports → reconstruction position
  is wrong. Re-trace the position chain.
- **Missing object**: something disappears at a cut → you forgot to reconstruct
  it.
- **Extra object**: something appears that shouldn't → you reconstructed a
  mobject that had already been removed.
- **Color/size mismatch**: reconstruction didn't replay a `.set_color()` or
  `.scale()` step.

---

## 9. Technique Catalog <a id="9-technique-catalog"></a>

### T1: Position-chain replay

**Problem**: Object X was `.move_to(A)`, then `.next_to(Y, DOWN)`, then
`group.animate.scale(0.8).to_edge(UP)`, then `.animate.shift(LEFT)`.

**Solution**: In reconstruction, replay the exact same calls in order:
```python
X = MathTex(…)
X.move_to(A)
X.next_to(Y, DOWN)
group = Group(X, …)
group.scale(0.8).to_edge(UP, buff=…)
X.shift(LEFT)
self.add(X)
```
Do NOT try to calculate the final absolute position by hand.

### T2: Transform-chain terminus

**Problem**: `A` was Transformed into `B`, then `B` was Transformed into `C`.
After both plays, `A` is still in the scene graph, but looks like `C`.

**Solution**: Build `C` fresh, position it as `C` would be, add it with the
variable name `A` (or whatever later code uses).

### T3: Loop-state capture

**Problem**: A for-loop scrolls rows, mutating `current_rows` list. You need to
know `current_rows` at the end.

**Solution**: Trace the loop manually. If the loop runs N iterations, figure out
which elements are in `current_rows` after all N. Then in reconstruction, build
exactly those elements at their final positions.

### T4: always_redraw tear-down

**Problem**: A `always_redraw(fn)` mobject is on screen at the cut point.

**Solution**: In the next scene, you have two choices:
  - (a) Re-create the `always_redraw` with the same function and ValueTracker
    initial value. This preserves interactivity if the next scene animates the
    tracker.
  - (b) Build a static snapshot (call the redraw function once to get the mobject,
    then add that). This is simpler but the object won't update.

Choose (a) if the next scene animates the tracker; (b) if the tracker is done.

### T5: Group(*self.mobjects) reconstruction

**Problem**: The code does `everything = Group(*self.mobjects)` and then animates
the group.

**Solution**: You must reconstruct every mobject that was on screen at that
moment, add them to the scene, THEN form the group, THEN apply the group's
transformation. Order matters: the group transform depends on the group's
bounding box, which depends on what's inside.

### T6: Invisible helper objects

**Problem**: A mobject is created and positioned but never added to the scene —
it's only used to compute positions (e.g., `dummy = MathTex("n").next_to(line, DOWN); y = dummy.get_y()`).

**Solution**: Reconstruct it in the same way (create + position + read) but do
NOT `self.add()` it. It's a computation aid, not a visual element.

### T7: Handling `self.remove()` vs `FadeOut()`

Both remove an object from the scene graph. The difference:
- `FadeOut` is animated (visible fade).
- `self.remove()` is instant.

For reconstruction: if an object was removed before the cut (by either method),
do not `self.add()` it. But if later code references it (e.g., reads its
position), you still need to create it in Python.

---

## 10. Common Pitfalls & How to Fix Them <a id="10-pitfalls"></a>

### P1: Forgetting `.set_opacity(0)` objects

Some code creates mobjects at opacity 0 (invisible "emitters" for
`TransformFromCopy`). These ARE in the scene graph. If you forget to reconstruct
them, `TransformFromCopy` calls that reference them will fail or look wrong.

**Fix**: scan for `.set_opacity(0)` and `self.add(thing)` where thing is
invisible. Reconstruct + add them.

### P2: Index-sensitive MathTex sub-objects

Code like `numerator[0][i].get_corner(UR)` depends on MathTex's internal
decomposition of the LaTeX string. If you change the LaTeX string even slightly
(e.g., different spacing), the indices may change.

**Fix**: Use *exactly* the same LaTeX strings as the original. Copy-paste; do not
retype.

### P3: Transform identity confusion

After `self.play(Transform(A, B))`, beginners often add `B` to the next scene.
But Manim keeps `A` in the graph (it just looks like `B`). If subsequent code
does `A.animate.shift(…)`, and your reconstruction added `B` instead of `A`,
you'll get a NameError or a visual mismatch.

**Fix**: Always use the **source** of the Transform as your variable name in
reconstruction. Build it to look like the **target**.

### P4: Relative positioning drift

`.next_to(other, RIGHT, buff=0.5)` depends on `other`'s current position. If
`other` was reconstructed at a slightly different position (e.g., due to
floating-point differences from a different call order), the dependent object
drifts.

**Fix**: Replay the *exact same call sequence* for `other` first. Don't try to
shortcut by hard-coding coordinates.

### P5: VGroup membership after Transform

`Transform(bars[i], targets[i])` makes `bars[i]` look like `targets[i]`, but
`bars[i]` is still a member of any VGroup it was added to. The VGroup's bounding
box updates.

**Fix**: When reconstructing a VGroup whose members were Transformed, build each
member as its post-Transform appearance, then add to the VGroup.

### P6: `always_redraw` + `clear_updaters()` ordering

If the original code calls `.clear_updaters()` and then does a final
`Transform`, you must NOT reconstruct with `always_redraw` — reconstruct with
the static post-Transform result.

### P7: Forgetting background color

Each Scene starts with the default background (black). If the original set a
custom `self.camera.background_color`, every split scene must set it too. This
is the most common "obvious" mistake.

### P8: `run_time` and `rate_func` differences

These don't affect the final visual state (only the animation speed), so they
don't matter for reconstruction. But DO preserve them in the animation calls
within each scene, or the timing will differ.

---

## 11. Worked Micro-Example <a id="11-micro-example"></a>

### Original (single scene)

```python
class Original(Scene):
    def construct(self):
        self.camera.background_color = "#16161d"
        sq = Square(color=BLUE).shift(LEFT * 2)
        self.play(Create(sq))
        self.wait(1)
        # --- we'll cut here ---
        ci = Circle(color=RED).shift(RIGHT * 2)
        self.play(Create(ci))
        self.play(sq.animate.shift(RIGHT * 4))  # sq moves to RIGHT*2
        self.wait(1)
```

### Analysis

**Cut point**: after `self.wait(1)` (line 5).

**Snapshot at boundary**:
- `sq`: a blue Square, at position LEFT*2. On screen. (Created + not removed.)
- Nothing else.

### Split

```python
BG = "#16161d"

class Part1(Scene):
    def construct(self):
        self.camera.background_color = BG
        sq = Square(color=BLUE).shift(LEFT * 2)
        self.play(Create(sq))
        self.wait(1)

class Part2(Scene):
    def construct(self):
        self.camera.background_color = BG
        # Reconstruct
        sq = Square(color=BLUE).shift(LEFT * 2)
        self.add(sq)
        # Animate
        ci = Circle(color=RED).shift(RIGHT * 2)
        self.play(Create(ci))
        self.play(sq.animate.shift(RIGHT * 4))
        self.wait(1)
```

Key observations:
- `sq` is rebuilt with the same constructor + `.shift(LEFT * 2)`.
- `self.add(sq)` — no animation.
- `ci` is created normally because it's new in this scene.

---

## Quick-Reference Checklist

Use this for every scene boundary:

```
□ What is self.camera.background_color?
□ List every mobject currently on screen (including opacity=0 ones).
□ For each: what is its position-chain? (creation → mutations → current)
□ For each: was it Transformed? What does it look like now?
□ For each: what variable name does subsequent code use to reference it?
□ Are there any invisible "helper" mobjects that code reads but doesn't display?
□ Are there any ValueTrackers / always_redraw in play?
□ Are there any VGroups whose membership matters?
□ Did I set background color?
□ Did I use self.add() (not self.play) for all reconstruction?
```

---

## Context-Window & Multi-Pass Strategy

If your context window is limited (<100k tokens) and the file is large (>800
lines):

1. **Pass 1**: Read the file in chunks. Output only the timeline annotation and
   cut-point list (no code). Save this plan to a file.
2. **Pass 2**: For each scene, read only the relevant chunk of the original file
   plus the plan. Write that scene's class. Save it.
3. **Pass 3**: Read all scene classes together. Extract shared code. Do final
   assembly.

Each pass requires only partial context. The plan file is the coordination
mechanism.
