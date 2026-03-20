from __future__ import annotations

import math
from collections import Counter
from pathlib import Path

from simulator.models import MeshGenerationReport, MeshQualityReport, ParachuteGeometry


def _surface_height(canopy_type: str, radius_m: float, radial_distance_m: float) -> float:
    rho = radial_distance_m / max(1e-9, radius_m)

    if canopy_type == "hemispherical":
        return math.sqrt(max(0.0, radius_m**2 - radial_distance_m**2))
    if canopy_type == "conical":
        return max(0.0, 0.85 * radius_m * (1.0 - rho))
    if canopy_type == "cruciform":
        modulation = 1.0 + 0.16 * math.sin(4.0 * math.pi * rho)
        return max(0.0, 0.70 * radius_m * (1.0 - rho) * modulation)
    if canopy_type == "ring_slot":
        slot = 1.0 - 0.20 * math.exp(-((rho - 0.65) ** 2) / 0.01)
        return max(0.0, 0.74 * radius_m * (1.0 - rho) * slot)

    ripple = 1.0 + 0.10 * math.sin(7.0 * math.pi * rho)
    return max(0.0, 0.58 * radius_m * (1.0 - rho) * ripple)


def _triangle_quality(
    vertices: list[tuple[float, float, float]],
    faces: list[tuple[int, int, int]],
) -> tuple[float, float]:
    min_angle = 180.0
    max_aspect = 1.0

    for a_idx, b_idx, c_idx in faces:
        a = vertices[a_idx]
        b = vertices[b_idx]
        c = vertices[c_idx]

        ab = math.dist(a, b)
        bc = math.dist(b, c)
        ca = math.dist(c, a)

        longest = max(ab, bc, ca)
        shortest = max(1e-9, min(ab, bc, ca))
        max_aspect = max(max_aspect, longest / shortest)

        for p, q, r in [(ab, ca, bc), (ab, bc, ca), (bc, ca, ab)]:
            cos_angle = (p * p + q * q - r * r) / max(1e-9, 2.0 * p * q)
            cos_angle = max(-1.0, min(1.0, cos_angle))
            angle = math.degrees(math.acos(cos_angle))
            min_angle = min(min_angle, angle)

    return min_angle, max_aspect


def _edge_quality(faces: list[tuple[int, int, int]]) -> tuple[int, int]:
    edge_use: Counter[tuple[int, int]] = Counter()
    for a, b, c in faces:
        edges = [(a, b), (b, c), (c, a)]
        for u, v in edges:
            edge = (u, v) if u <= v else (v, u)
            edge_use[edge] += 1

    boundary = sum(1 for count in edge_use.values() if count == 1)
    non_manifold = sum(1 for count in edge_use.values() if count > 2)
    return boundary, non_manifold


def build_canopy_mesh(
    parachute: ParachuteGeometry,
    radial_segments: int,
    circumferential_segments: int,
) -> tuple[list[tuple[float, float, float]], list[tuple[int, int, int]]]:
    radius_m = parachute.diameter_m / 2.0
    inner_radius_m = radius_m * parachute.vent_ratio

    ring_count = radial_segments + 1
    vertices: list[tuple[float, float, float]] = []
    ring_indices: list[list[int]] = []

    for ring in range(ring_count):
        blend = ring / max(1, radial_segments)
        radial_distance = inner_radius_m + blend * (radius_m - inner_radius_m)
        ring_vertex_indices: list[int] = []

        for slice_idx in range(circumferential_segments):
            theta = 2.0 * math.pi * slice_idx / circumferential_segments
            x = radial_distance * math.cos(theta)
            y = radial_distance * math.sin(theta)
            z = _surface_height(parachute.canopy_type, radius_m, radial_distance)
            vertices.append((x, y, z))
            ring_vertex_indices.append(len(vertices) - 1)

        ring_indices.append(ring_vertex_indices)

    faces: list[tuple[int, int, int]] = []
    for ring in range(ring_count - 1):
        current_ring = ring_indices[ring]
        next_ring = ring_indices[ring + 1]

        for slice_idx in range(circumferential_segments):
            next_slice = (slice_idx + 1) % circumferential_segments

            a = current_ring[slice_idx]
            b = current_ring[next_slice]
            c = next_ring[slice_idx]
            d = next_ring[next_slice]

            faces.append((a, c, d))
            faces.append((a, d, b))

    return vertices, faces


def _write_obj(
    output_path: Path,
    vertices: list[tuple[float, float, float]],
    faces: list[tuple[int, int, int]],
) -> None:
    lines: list[str] = []
    lines.append("o canopy_mesh")
    for x, y, z in vertices:
        lines.append(f"v {x:.6f} {y:.6f} {z:.6f}")
    for a, b, c in faces:
        lines.append(f"f {a + 1} {b + 1} {c + 1}")
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def generate_mesh_report(
    parachute: ParachuteGeometry,
    output_obj_path: str,
    radial_segments: int = 24,
    circumferential_segments: int = 48,
) -> MeshGenerationReport:
    radial_segments = max(8, radial_segments)
    circumferential_segments = max(16, circumferential_segments)

    vertices, faces = build_canopy_mesh(
        parachute=parachute,
        radial_segments=radial_segments,
        circumferential_segments=circumferential_segments,
    )
    min_angle, max_aspect = _triangle_quality(vertices, faces)
    boundary_edges, non_manifold_edges = _edge_quality(faces)

    warnings: list[str] = []
    if min_angle < 18.0:
        warnings.append("Low minimum triangle angle may reduce solver stability.")
    if max_aspect > 7.0:
        warnings.append("High triangle aspect ratio detected; consider more radial segments.")
    if non_manifold_edges > 0:
        warnings.append("Non-manifold edges detected in generated canopy mesh.")

    cfd_ready = min_angle >= 18.0 and max_aspect <= 7.0 and non_manifold_edges == 0

    output_path = Path(output_obj_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    _write_obj(output_path, vertices, faces)

    return MeshGenerationReport(
        canopy_type=parachute.canopy_type,
        radial_segments=radial_segments,
        circumferential_segments=circumferential_segments,
        vertex_count=len(vertices),
        face_count=len(faces),
        obj_path=str(output_path),
        quality=MeshQualityReport(
            min_triangle_angle_deg=min_angle,
            max_aspect_ratio=max_aspect,
            boundary_edges=boundary_edges,
            non_manifold_edges=non_manifold_edges,
            cfd_ready=cfd_ready,
            warnings=warnings,
        ),
    )
