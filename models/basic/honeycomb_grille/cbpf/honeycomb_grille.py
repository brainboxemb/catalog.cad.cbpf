"""Honeycomb grille: first-stage mounting flange."""

from cbpf import *


@component
class HoneycombGrille:
    """Centered mounting flange with equal corner setbacks."""

    size_mm = 100
    flange_chamfer_mm = 10
    flange_thickness_mm = 3

    def build(self):
        """Draw and extrude the mounting flange."""
        half_size = half(self.size_mm)
        c = self.flange_chamfer_mm
        flat = self.size_mm - 2 * c

        with Sketch("Mounting flange", plane=Plane.XY) as profile:
            # Equal setbacks on the two sides of each original square corner.
            Path2D([
                Start(-half_size + c, -half_size),
                Right(flat),
                LineBy(c, c),
                Up(flat),
                LineBy(-c, c),
                Left(flat),
                LineBy(-c, -c),
                Down(flat),
                Close(),
            ])
        return profile.extrude(self.flange_thickness_mm).with_appearance("#FFD21A")
