# Copyright © 2018–2026 3D geoinformation group, TU Delft, S. Vitalis and G. Stavropoulou.
# Licensed under the Apache License, Version 2.0. See LICENSE file for details.

from core.geometry import GeometryReader, VerticesCache


def test_geometry_level_attributes_keep_untyped_surfaces():
    geometry = [
        {
            "type": "MultiSurface",
            "lod": "2",
            "boundaries": [[[0, 1, 2]], [[3, 4, 5]]],
            "semantics": {
                "surfaces": [{"type": "RoofSurface"}],
                "values": [0, None],
                "+rf_azimuth": [10.0, 20.0],
            },
        }
    ]
    vertices = [[float(i), 0.0, 0.0] for i in range(6)]
    geometry_reader = GeometryReader(VerticesCache(vertices=vertices))

    polygons, semantics = geometry_reader.get_polygons(geometry, ["rf_azimuth"])

    assert len(polygons) == 2
    assert len(semantics) == 2
    assert semantics[0] == {"type": "RoofSurface", "rf_azimuth": "10.0"}
    assert semantics[1] == {"rf_azimuth": "20.0"}
    assert geometry_reader.skipped_geometries() == 0
