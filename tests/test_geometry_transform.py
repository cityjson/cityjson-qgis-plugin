# Copyright © 2018–2026 3D geoinformation group, TU Delft, S. Vitalis and G. Stavropoulou.
# Licensed under the Apache License, Version 2.0. See LICENSE file for details.

from core.geometry import GeometryReader, TransformedVerticesCache, VerticesCache
from qgis.core import QgsPoint


def test_transformed_vertices_cache_applies_matrix_and_translation():
    vertices_cache = VerticesCache(vertices=[[1.0, 2.0, 3.0]])
    transformed = TransformedVerticesCache(
        vertices_cache,
        QgsPoint(10.0, 20.0, 30.0),
        [
            2.0, 0.0, 0.0, 0.0,
            0.0, 3.0, 0.0, 0.0,
            0.0, 0.0, 4.0, 0.0,
            0.0, 0.0, 0.0, 1.0,
        ],
    )

    point = transformed.get_vertex(0)

    assert (point.x(), point.y(), point.z()) == (12.0, 26.0, 42.0)


def test_geometry_instance_applies_transformation_matrix():
    vertices_cache = VerticesCache(vertices=[[0.0, 0.0, 0.0]])
    geometry_templates = {
        "templates": [
            {
                "type": "MultiSurface",
                "lod": "2",
                "boundaries": [[[0, 1, 2]]],
            }
        ],
        "vertices-templates": [[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.0, 1.0, 0.0]],
    }
    geometry_reader = GeometryReader(vertices_cache, geometry_templates)
    geometry = [
        {
            "type": "GeometryInstance",
            "template": 0,
            "boundaries": [0],
            "transformationMatrix": [
                2.0, 0.0, 0.0, 0.0,
                0.0, 2.0, 0.0, 0.0,
                0.0, 0.0, 2.0, 0.0,
                0.0, 0.0, 0.0, 1.0,
            ],
        }
    ]

    polygons, _ = geometry_reader.get_polygons(geometry)

    coordinates = [(p.x(), p.y(), p.z()) for p in polygons[0][0]]
    assert coordinates == [(0.0, 0.0, 0.0), (2.0, 0.0, 0.0), (0.0, 2.0, 0.0)]
