# Decisions
- Public GitHub by owner instruction. No Pages deployment.
- MIT Anatomy 1482e8469b0a9e0d8cc18ea2740a01423d29ae80 fetched at setup. See ANATOMY-LICENSE. Original slabOf, projection, recorded slabs, settle and auditOrExit. Static pose only, one-unit depth sampling. Arrow and particle symbols are separate SVG annotations. White technical slide with labels per brief.
- Keep a small scene format pending adapter work. Chromium renders PNG. PptxGenJS (MIT) draws annotations over the rendered solids. Native 3D face conversion remains open.
- Plasma v2 separates a reusable transparent asset from the annotated white figure. Materials use Anatomy geometry with custom SVG shading. Fixed screen-space leaders require visual review. Keep v1 as the slide benchmark.
- Use one branch and PR per phase to simplify mobile review. Separate commits preserve individual revisions. Keep feat/bootstrap as the MVP branch after PR #2 lands there.
