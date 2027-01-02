## Design

This model follows the [original tutorial](https://www.youtube.com/watch?v=1drd47u-dHA).
The front profile is 140 × 140 mm, with R20 corners, a Ø90 through
bore and an 8 mm opening to the bottom. The body is 100 mm deep.

The raised top pad is a 48 × 16 mm center-point slot, 2 mm high.
Three Ø4 ribs run along one side for 40 mm. The lowest rib center is
62 mm below the top. The rib pitch is provisionally 10 mm, with the
rib lengths centered in the depth.

Four Ø12 holes on each end face are 3 mm deep on a centered
100 × 100 mm grid. A 1 mm wide, 3 mm deep groove surrounds the
ribs and continues across the housing.

## Finishing

The outer ends have R8 fillets; the slit and bore have R2 fillets.
The raised pad has R1.5, the rib ends R1.99, and the blind hole
entrances and groove lips R1. The model selects these edges from
the original sketches and applied features instead of fixed edge points.

## Verification status

The tutorial uses three ribs. Changing their count when regenerating from
Python is supported; changing the count inside the generated SolidCraft
file can leave rib-end fillets missing or invalid. Other tested dimensions
remain editable. A small difference in corner blends between CAD kernels
is documented in [issue #694](https://github.com/brainboxemb/catalog.cad.cbpf/issues/694).
