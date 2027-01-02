"""Independent geometry and six saved parameter edits for both extrusions."""

from math import isclose, radians, sqrt, tan


def _check(body, size=100, flange=10, thickness=3, corner=30, height=12, angle=-30):
    """Integrate the uniformly offset upper cross-section along its height."""
    d = height * tan(radians(angle))
    perimeter = 4 * (size - 2 * corner) + 4 * sqrt(2) * corner
    area = size**2 - 2 * corner**2
    k = 8 * (sqrt(2) - 1)
    expected = thickness * (size**2 - 2 * flange**2)
    expected += height * (area + perimeter * d / 2 + k * d**2 / 3)
    assert isclose(body.volume, expected, abs_tol=0.05, rel_tol=0)
    for actual, target in (
        (body.minimum, (-size / 2, -size / 2, 0)),
        (body.maximum, (size / 2, size / 2, thickness + height)),
    ):
        assert all(
            isclose(a, b, abs_tol=0.01, rel_tol=0)
            for a, b in zip(actual, target, strict=True)
        )


def test_size(model):
    """Both square sketches follow the common side dimension."""
    _check(model.edit("size_mm", 110), size=110)


def test_corner_setback(model):
    """Change all four lower setbacks without changing the upper sketch."""
    _check(model.edit("flange_chamfer_mm", 12), flange=12)


def test_thickness(model):
    """The upper sketch follows the changed top face of the flange."""
    _check(model.edit("flange_thickness_mm", 4), thickness=4)


def test_upper_setback(model):
    """Change all four upper setbacks independently of the flange."""
    _check(model.edit("upper_chamfer_mm", 25), corner=25)


def test_upper_height(model):
    """Change upper height at the original taper angle."""
    _check(model.edit("upper_height_mm", 14), height=14)


def test_upper_taper(model):
    """Change the native extrusion angle at the original height."""
    _check(model.edit("upper_taper_deg", -20), angle=-20)
