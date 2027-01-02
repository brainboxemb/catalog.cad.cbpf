# Honeycomb Grille — first stage

## Intended geometry

Both sketches are centered on the same XY origin. Z=0 is the bottom of
the mounting flange. The lower sketch is a 100 × 100 mm square with
10 mm equal-distance chamfers at all four corners, extruded by 3 mm.
The next sketch is on the flange top at Z=3. It is another 100 mm square,
this time with 30 mm corner setbacks. Extrude it by 12 mm with a -30
degree taper and join it to the flange.

## Independent measurements

For square side L and equal corner setback c, subtract four triangular
areas c²/2. The remaining octagonal area is A=L²−2c². The flange
volume is 3(100²−2·10²)=29400 mm³. Its bounds are (-50,-50,0)
to (50,50,3), with one closed solid.

The upper sketch has area 8200 mm². Its perimeter is
P=4(L−2c)+4√2·c, with L=100, c=30. All eight interior angles
are 135 degrees. A uniform inward edge offset d at a given elevation
reduces the area to A−P·d+8(√2−1)d². For height h=12 and angle
30 degrees the maximum inward offset is d=h·tan(30°).
The upper volume is h[A−P·d/2+8(√2−1)d²/3].

| Quantity | Expected value |
| --- | ---: |
| Upper end width | 86.143593539449 mm |
| Upper end corner setback | 25.941552510582 mm |
| Upper extrusion volume | 85330.626471525 mm³ |
| Joined solid volume | 114730.626471525 mm³ |
| Joined bounds | (-50,-50,0) to (50,50,15) mm |

The upper values assume an inward offset normal to each edge, not
uniform scaling of the octagonal profile. The given -30 degree taper
specifies that contraction in the existing CBPF taper convention.

## Verification of the first stage

The class-based CBPF S0200 candidate passed the independent full-stage
diagnostic [53311940169](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53311940169).
It produced one closed body, volume 114730.62647152507 mm³ and the
expected top area. Two sketches and two native extrusions; no additional
construction plane or loft. Save/reopen, edit and restore all six
dimensions. The focused S0200 comparison 53312911928 and full Draft
53312844362 also passed the tapered-region and regression tests.
The catalog checks preserve the independent reference, 0.01 mm and
0.05 mm³ absolute limits and test all six dimensions independently.
Catalog execution is required after adoption of the accepted snapshot.

The separate native sketch corner-chamfer API request #304 remains
open. The eight straight sketch segments are dimension-driven.
