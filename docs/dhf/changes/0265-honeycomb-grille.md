# Change 0265 — Honeycomb Grille tutorial

| Item | Definition |
| --- | --- |
| Status | Draft; first construction stage |
| Decision | Maintainer supplied the first two sketch dimensions and extrusion settings, 2027-01-02 |
| Issue | [#695](https://github.com/brainboxemb/catalog.cad.cbpf/issues/695) |
| Baseline | `ad57954245f0e3678e62e1175448f7359f0a61e3` |
| Dependencies | Catalog pin S0193, SolidCraft 0.79.0 |
| Source | [SolidCraft: 3D modeling step by step - Exercise 2](https://www.youtube.com/watch?v=cgile4qB4mg) |

## Summary

Build the initial mounting flange and the inward-tapered upper housing.
Both sketches start from a centered 100 mm square with equal-distance
corner bevels. The upper extrusion is 12 mm, with a -30 degree taper.
Keep the model inactive until the remaining tutorial features are supplied.

## Intended behavior and construction

| Step | Sketch and operation |
| --- | --- |
| 1 | XY sketch, centered 100 × 100 mm square, four 10 mm equal-distance chamfers |
| 2 | Extrude 3 mm in +Z |
| 3 | Sketch on the top face, centered 100 × 100 mm square, four 30 mm equal-distance chamfers |
| 4 | Extrude 12 mm in +Z, taper -30 degrees, join to flange |

The screenshot shows a 10 mm distance field; the maintainer's explicit
12 mm instruction takes precedence. The shared center, four chamfered
corners and a joined housing are interpretations of the supplied views.
The overall nominal height of the joined housing is 15 mm.

## Requirements and independent verification

| ID | Requirement | Independent check |
| --- | --- | --- |
| R1 | Square mounting flange, 100 mm sides, 10 mm equal setbacks | 8 straight profile edges; area 9800 mm²; envelope 100 × 100 mm |
| R2 | 3 mm flange extrusion | One closed body, volume 29400 mm³, bounds Z 0–3 |
| R3 | Upper section with four 30 mm equal setbacks | Initial section area 8200 mm², upper sketch on flange top |
| R4 | 12 mm extrusion with inward taper of 30 degrees | Top width 86.1435935394 mm, top corner setback 25.9415525106 mm; combined volume 114730.626471525 mm³; Z max 15 |
| R5 | Editable dimensions | Saved edits to the flange size/chamfer/thickness and, when supported, the upper setback, height and taper |
| R6 | Preserve requested CAD construction | Two sketches and two extrusions; no arbitrary helper plane or loft substitution |
| R7 | TEST preview | Exact source and measured geometry, no permanent activation |

Use absolute limits of 0.01 mm and 0.05 mm³ for these independently
calculable planar solids. The full-volume calculation is in the
model verification specification.

## API review and limitation

The current catalog pin and accepted S0199 both provide Path2D, relative
straight segments, Sketch and finite extrude with taper_deg. Native
post-construction 2D chamfer is not in the public API (CBPF #304).
The initial flange expresses the exact chamfered-square outline using
a dimension-driven Path2D with four diagonal segments.

The current ExtrudeIR rejects a nonzero taper on Path2D or Polygon2D,
even for one simple closed convex region. Only a rectangle or circle
is admitted. This is a verified CBPF definition restriction, not a
demonstrated SolidCraft limitation. The requested upper sketch and
`profile.extrude(height, taper_deg=-30)` must be tested separately
against the SolidCraft operation and the generic taper request #450.
Do not add a different geometric construction to bypass the restriction.

## Rollout

1. Reserve this change and verify the lower flange in a focused TEST build.
2. Establish SolidCraft's behavior for the exact upper profile and taper.
3. Review the required upstream public behavior before starting a new CBPF step.
4. Adopt the accepted upstream revision and finish the two-extrusion stage.
5. Continue the later tutorial steps from the supplied dimensions.

## Scope, risks and rollback

No holes, grille cells, wall thicknesses or other later geometry are inferred.
No shared runtime or verification change is included. The previous Split
Clamp Block integration is independent. A failed stage remains a draft.
Revert this branch's source through normal integration if the construction
does not match the tutorial.

## Open questions

- Later hole positions, inner opening and honeycomb details: awaiting tutorial steps.
- Exact support for tapered polygon extrusion on the pinned backend: probe pending.
