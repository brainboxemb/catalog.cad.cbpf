"""Independently verify the mounting flange and its editable dimensions."""

from math import isclose


def _check(body, size, chamfer, thickness):
    expected = (size**2 - 2 * chamfer**2) * thickness
    assert isclose(body.volume, expected, abs_tol=0.05, rel_tol=0)
    assert all(
        isclose(a, b, abs_tol=0.01, rel_tol=0)
        for a, b in zip(body.size, (size, size, thickness), strict=True)
    )


def test_size(model):
    """Changing the square size preserves all four corner setbacks."""
    _check(model.edit("size_mm", 110), 110, 10, 3)


def test_corner_setback(model):
    """All four equal chamfers follow one dimension."""
    _check(model.edit("flange_chamfer_mm", 12), 100, 12, 3)


def test_thickness(model):
    """The mounting flange thickness is editable."""
    _check(model.edit("flange_thickness_mm", 4), 100, 10, 4)
