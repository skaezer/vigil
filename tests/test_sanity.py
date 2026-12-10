import vigil


def test_package_importable() -> None:
    """Vérifie que le paquet vigil s'importe correctement."""
    assert vigil is not None
