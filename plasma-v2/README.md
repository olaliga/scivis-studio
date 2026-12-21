# Ion-assisted silicon etching
The substrate, two raised regions and two patterned mask strips frame a recessed floor. Six Ar⁺ glyphs and trails represent directional bombardment. Neutral Cl symbols arrive from varied directions. A magnifier shows surface Si–Cl sites, ion-assisted removal and an outgoing product symbol. Particle counts, spacing, colours and the ideal profile are illustrative. No quantitative simulation.

[Sources and assumptions](../plasma/knowledge.md). The inset is schematic, omits subsurface bonds, and does not specify product stoichiometry or imply an elementary reaction sequence.

![Annotated section](figure.png)

- [White figure](figure.svg) · [transparent artwork](art.svg) · [transparent PNG](art.png) · [offline preview](preview.html)
- Download the HTML and open locally for a Traditional Chinese explanation, zoom and annotation toggle. GitHub does not execute HTML in the repository viewer.
- Follow the [installation guide](../INSTALL.md). From the repository root, run `npm run render -- plasma-v2` to generate a verified copy under drafts/. Append `--in-place` only to replace the current outputs.
- scene.json describes the reference view, section, palettes and ion positions. Ion tuples hold world x,y and screen y for the symbol. Annotation and neutral placement use this camera. Check placement after geometry edits. In SVG the front and side faces of the continuous Si section share a cut group. Adjust this together with the solids when editing by hand.
- The five solids use the upstream kit. Depth, clearance and support checks cover these solids only. Particle marks, the detail view and leaders are SVG overlays. Inspect those visually. The transparent artwork should be captioned as conceptual when reused. No PowerPoint conversion in v2.
