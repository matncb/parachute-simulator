# Coding Standards

## 1. Strictly English
*   Variables, functions, class names: English only.
*   Comments: English only. Provide mathematical justification alongside complex code blocks.

## 2. Naming Conventions (Python/C++)
*   **Classes**: `PascalCase`
*   **Functions/Variables**: `snake_case` in Python, `camelCase` or `snake_case` in C++ based on Google Style Guide.
*   **Physical Quantities**: Standard notation but readable. E.g., `drag_coefficient_cd` instead of just `c`.

## 3. Self-Documenting Physical Limits
All physics-related functions must denote units in their docstrings.
```python
def calculate_dynamic_pressure(density_kg_m3: float, velocity_m_s: float) -> float:
    """
    Calculates dynamic pressure (q).
    Returns pressure in Pascals (Pa).
    """
    if density_kg_m3 <= 0:
        raise ValueError("Density must be strictly positive.")
    return 0.5 * density_kg_m3 * (velocity_m_s ** 2)
```
