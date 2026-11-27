# What Matrices Actually Do to Space: Linear Transformations in $\mathbb{R}^2$

A 5-minute mathematical animation explainer developed with **Manim Community Edition** (v0.22.1) for the **Mathematics III(M3)** internal assessment.

---

## 1. Project Overview

- **Project Title:** What Matrices Actually Do to Space
- **Topic:** Linear Transformations in $\mathbb{R}^2$
- **Course:** Mathematics III(M3)
- **Student Name:** Krishna Srivastava
- **URN:** E25B070641
- **Target Resolution:** $1920 \times 1080$ (1080p), 30 FPS, 16:9 Aspect Ratio
- **Total Duration:** 299.47 seconds (~5 minutes) across 6 independently renderable scenes.
- **Video Link:** https://drive.google.com/file/d/1TojvGPyF_Q3qUjWPYBU9X1xnnNODhWA-/view?usp=sharing
---

## 2. Mathematical Framework

A function $T: \mathbb{R}^2 \to \mathbb{R}^2$ is a **linear transformation** if and only if it satisfies two core axioms:
1. **Additivity:**
   $$T(\mathbf{u} + \mathbf{v}) = T(\mathbf{u}) + T(\mathbf{v}) \quad \forall \mathbf{u}, \mathbf{v} \in \mathbb{R}^2$$
2. **Homogeneity (Scalar Multiplication):**
   $$T(c\mathbf{v}) = c\,T(\mathbf{v}) \quad \forall c \in \mathbb{R},\, \mathbf{v} \in \mathbb{R}^2$$

### The Basis Vector Bridge
Every vector $\mathbf{v} = \begin{bmatrix} x \\ y \end{bmatrix}$ in $\mathbb{R}^2$ is uniquely decomposed as a linear combination of the standard basis vectors:
$$\mathbf{v} = x\hat{\mathbf{i}} + y\hat{\mathbf{j}} = x\begin{bmatrix} 1 \\ 0 \end{bmatrix} + y\begin{bmatrix} 0 \\ 1 \end{bmatrix}$$

Applying the transformation $T$:
$$T(\mathbf{v}) = T(x\hat{\mathbf{i}} + y\hat{\mathbf{j}}) = x\,T(\hat{\mathbf{i}}) + y\,T(\hat{\mathbf{j}})$$

Therefore, any linear transformation is completely determined by where it sends the basis vectors $\hat{\mathbf{i}}$ and $\hat{\mathbf{j}}$. Packing these column vectors into a matrix gives:
$$A = \begin{bmatrix} T(\hat{\mathbf{i}}) & T(\hat{\mathbf{j}}) \end{bmatrix} = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$$
And for any vector $\mathbf{v} = \begin{bmatrix} x \\ y \end{bmatrix}$:
$$T(\mathbf{v}) = A\mathbf{v} = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = x\begin{bmatrix} a \\ c \end{bmatrix} + y\begin{bmatrix} b \\ d \end{bmatrix} = \begin{bmatrix} ax + by \\ cx + dy \end{bmatrix}$$

---

## 3. Visual Design & Color Palette

Inspired by Grant Sanderson's *3Blue1Brown* aesthetic, the video uses a consistent dark-theme palette designed for maximum visual hierarchy and geometric contrast:

| Element | Color Hex | Visual Purpose |
|---|---|---|
| **Background** | `#0D1117` | GitHub deep dark slate for zero eye strain |
| **Primary Text** | `#F8FAFC` | Crisp off-white typography and LaTeX equations |
| **Muted Text / Grid** | `#94A3B8` / `#334155` | Subtle coordinates, borders, and non-intrusive grid lines |
| **Basis Vector 1 ($\hat{\mathbf{i}}$ / Col 1)** | `#4ADE80` | Emerald Green (X-basis tracking) |
| **Basis Vector 2 ($\hat{\mathbf{j}}$ / Col 2)** | `#F87171` | Coral Red (Y-basis tracking) |
| **Example Vector ($\mathbf{v}$ / Resultant)** | `#FACC15` | Amber Gold (resultant vectors, match highlights) |
| **Highlighted Shapes / Cards** | `#60A5FA` | Sky Blue (unit squares, HUD headings, accents) |
| **HUD Container** | `#161B22` | Translucent slate cards with `#30363D` borders |

---

## 4. Scene Timing & Narration Pacing Report

Each scene has been choreographed with purposeful pauses to allow seamless manual voice-over narration:

| Scene # | Scene Class | Actual Runtime | Target Runtime | Pedagogical Focus |
|---|---|---|---|---|
| **Scene 1** | `HookScene` | **34.47s** | 35.0s | Dynamic shear deformation, course & student title sequence |
| **Scene 2** | `ConceptScene` | **39.93s** | 40.0s | Mathematical definition: Additivity & Homogeneity under shear |
| **Scene 3** | `BasisScene` | **55.00s** | 55.0s | Standard basis vectors $\hat{\mathbf{i}}, \hat{\mathbf{j}}$, tip-to-tail addition, $T(\mathbf{v})$ |
| **Scene 4** | `WorkedExampleScene` | **85.00s** | 85.0s | Split-screen: $A = \begin{bmatrix}1&1\\0&1\end{bmatrix}$ columns, arithmetic reveal, geometric proof |
| **Scene 5** | `InterpretationScene`| **54.93s** | 55.0s | Gallery: Horizontal Stretch, 90° CCW Rotation, Shear, Invariants & AI Applications |
| **Scene 6** | `SummaryScene` | **30.13s** | 30.0s | 3 Key Takeaways, Thesis Quote, Credits & AI Disclosure |
| **TOTAL** | *Full Project* | **299.47s** | **300.0s** | **Exact 5-minute video duration** |

---

## 5. Project Directory Structure

```text
M3_AnimationVideo_LinearTransformations/
├── _Code/
│   ├── config.py              # Central metadata, colors, timing & plane utilities
│   ├── main.py                # Master entry point exporting all 6 scenes
│   ├── requirements.txt       # Dependencies
│   └── scenes/
│       ├── __init__.py
│       ├── scene1_hook.py            # HookScene (~35s)
│       ├── scene2_concept.py         # ConceptScene (~40s)
│       ├── scene3_basis.py           # BasisScene (~55s)
│       ├── scene4_worked_example.py  # WorkedExampleScene (~85s)
│       ├── scene5_interpretation.py   # InterpretationScene (~55s)
│       └── scene6_summary.py         # SummaryScene (~30s)
├── Code -> _Code              # Symlink ensuring compatibility with both Code/ and _Code/ paths
├── media/                     # Rendered videos, frames, and LaTeX SVG caches
├── manim.cfg                  # 1920x1080 30FPS Cairo configuration
├── requirements.txt           # Root requirements
├── .gitignore                 # Excludes venv, media, caches, tex logs
└── README.md                  # Comprehensive documentation and viva guide
```

---

## 6. How to Run and Render

### Prerequisites
Activate the existing virtual environment:
```bash
source .venv/bin/activate
```

### Rapid Low-Quality Previews (480p, 15 FPS)
To quickly check animations or inspect timing:
```bash
# Render any individual scene:
manim -ql _Code/main.py HookScene
manim -ql _Code/main.py ConceptScene
manim -ql _Code/main.py BasisScene
manim -ql _Code/main.py WorkedExampleScene
manim -ql _Code/main.py InterpretationScene
manim -ql _Code/main.py SummaryScene

# Or render all scenes sequentially:
for s in HookScene ConceptScene BasisScene WorkedExampleScene InterpretationScene SummaryScene; do
  manim -ql _Code/main.py $s
done
```

### Production High-Quality Render (1080p, 30 FPS, 16:9)
Targeting the final internal assessment submission at full resolution:
```bash
# Render all six scenes at 1080p 30 FPS:
manim -qh _Code/main.py HookScene
manim -qh _Code/main.py ConceptScene
manim -qh _Code/main.py BasisScene
manim -qh _Code/main.py WorkedExampleScene
manim -qh _Code/main.py InterpretationScene
manim -qh _Code/main.py SummaryScene
```

The rendered high-definition MP4 files will be generated in:
`media/videos/main/1080p30/`

---

## 7. Configuring Student Information

To update student metadata across all scenes and closing credits, edit `_Code/config.py`:
```python
STUDENT_NAME = "Krishna Srivastava"
STUDENT_ID = "E25B070641"
COURSE_NAME = "Mathematics III(M3)"
PROJECT_TITLE = "What Matrices Actually Do to Space"
PROJECT_SUBTITLE = "Understanding Linear Transformations in R²"
```
Changes in `config.py` immediately propagate to `HookScene`, `WorkedExampleScene`, `SummaryScene`, and `main.py`.

---

## 8. Code Architecture & Viva Defense Guide

During an internal viva or practical examination, examiners often ask about design choices, mathematical foundations, and rendering mechanics. Here is a structured defense guide:

### Q1: Why use Manim Community Edition instead of manimlib?
- **Answer:** Manim Community (`manim`) is the modern, actively maintained, well-documented fork backed by the open-source community, adhering to PEP 8 standards, providing stable Cairo rendering, and supporting robust headless environments. `manimlib` (3b1b's personal library) relies on custom OpenGL contexts that are fragile across different operating systems.

### Q2: How does `ApplyMatrix` work under the hood?
- **Answer:** `ApplyMatrix(matrix, mobject)` applies a $2 \times 2$ (or $3 \times 3$) matrix transformation to the vertices/points array (`points`) of a vector mobject. For every point $\mathbf{p} = (x, y, 0)$, it computes $\mathbf{p}' = M \mathbf{p}$ over the animation run time using linear interpolation.
- **Critical Architectural Insight:** In split-screen scenes where the `NumberPlane` is translated away from the screen origin, standard `ApplyMatrix` would shear around screen $(0,0,0)$, causing the plane's origin to drift. In `WorkedExampleScene`, we passed `about_point=origin`, ensuring that the plane's local $(0,0)$ remains strictly stationary during the transformation ($T(\mathbf{0}) = \mathbf{0}$).

### Q3: Why is tip-to-tail vector addition preserved under linear transformations?
- **Answer:** Consider vector addition $\mathbf{w} = \mathbf{u} + \mathbf{v}$. Geometrically, $\mathbf{u}$ starts at origin $\mathbf{0}$ and ends at $\mathbf{u}$; $\mathbf{v}$ starts at $\mathbf{u}$ and ends at $\mathbf{u} + \mathbf{v}$. Under transformation $A$, the points map to:
  $$\mathbf{0} \to A\mathbf{0} = \mathbf{0}$$
  $$\mathbf{u} \to A\mathbf{u}$$
  $$\mathbf{u} + \mathbf{v} \to A(\mathbf{u} + \mathbf{v}) = A\mathbf{u} + A\mathbf{v}$$
  The transformed segment $A\mathbf{v}$ starts exactly where $A\mathbf{u}$ ends. Thus, the vector triangle never breaks.

### Q4: Why are matrix columns colored green and red?
- **Answer:** To make abstract algebra intuitive. Column 1 is the transformed first basis vector $T(\hat{\mathbf{i}}) = A\begin{bmatrix} 1 \\ 0 \end{bmatrix}$, colored green (`#4ADE80`). Column 2 is the transformed second basis vector $T(\hat{\mathbf{j}}) = A\begin{bmatrix} 0 \\ 1 \end{bmatrix}$, colored red (`#F87171`). Multiplying $A \begin{bmatrix} x \\ y \end{bmatrix} = x(\text{Col 1}) + y(\text{Col 2})$ directly shows that matrix multiplication is simply taking $x$ copies of green and $y$ copies of red.

### Q5: How do linear transformations connect to Computer Graphics and Machine Learning?
- **Answer:**
  - In **Computer Graphics**, vertex shaders apply $4 \times 4$ homogeneous transformation matrices to 3D meshes to handle camera rotation, scaling, and perspective projection at 60+ FPS.
  - In **Machine Learning**, every dense layer in a neural network performs a linear map $\mathbf{z} = W\mathbf{x} + \mathbf{b}$, rotating and warping feature space before an activation function ($\sigma$) applies non-linearity.

---

## 9. Academic References & Disclosures

### References
1. **Grant Sanderson (3Blue1Brown)** — *Essence of Linear Algebra* video series.
2. **Gilbert Strang** — *Linear Algebra and Its Applications*, 5th Edition, Cengage Learning.
3. **Manim Community Documentation** — [https://docs.manim.community/](https://docs.manim.community/)

### AI Tooling Disclosure
In accordance with academic integrity guidelines:
- **ChatGPT (OpenAI):** Utilized for pedagogical scripting, narration timing outline, and conceptual storyline.
- **Antigravity (Google DeepMind):** Utilized for Manim Community code implementation, geometric debugging, layout positioning, and frame verification.
