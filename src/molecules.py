"""
molecules.py
----------------
Helper functions to generate molecular geometry strings for PySCF.
Includes specific symmetry-breaking noise for C4H4 stability.
"""

import numpy as np

def get_h3_plus_geometry(d: float = 0.0, bond_length: float = 0.87) -> list:
    """
    Generates H3+ geometry with C2v distortion (Q_y mode).
    
    Args:
        d (float): C2v distortion parameter in Angstrom.
                   d = 0 -> D3h (Equilateral)
                   d > 0 -> Distortion
        bond_length (float): Base H-H bond length.
        
    Returns:
        list: PySCF atom list format [['H', (x, y, z)], ...]
    """
    R = bond_length
    h = R * np.sqrt(3) / 2  # Height of equilateral triangle
    
    x = R / 2.0
    y1 = (2.0 / 3.0) * h    # Apex H
    y2 = (-1.0 / 3.0) * h   # Base H
    
    # Apply C2v distortion
    h1_y = y1 + d
    h2_y = y2 - (d / 2.0)
    h3_y = y2 - (d / 2.0)
    
    h_coords = [
        ['H', (0.0, h1_y, 0.0)],      # Apex
        ['H', (-x, h2_y, 0.0)],       # Left
        ['H', (x, h3_y, 0.0)]         # Right
    ]
    
    return h_coords


def get_c4h4_geometry(distortion: float = 0.075) -> str:
    """
    Generates C4H4 geometry with 'The Secret Sauce' (Symmetry Breaking).
    
    CRITICAL: Includes small Z-axis noise to prevent orbital degeneracy issues 
    in PySCF active space selection for square geometries.
    
    Args:
        distortion (float): Distortion from square geometry (Angstrom).
    
    Returns:
        str: Geometry string compatible with PySCF.
    """
    # 1. Base parameters
    R_CC_square = 1.44
    y_C = R_CC_square / 2.0
    x_C = (R_CC_square + distortion) / 2.0
    
    # 2. Hydrogen extrapolation
    delta = 0.75  
    
    # 3. Symmetry Breaking Noise (Crucial for correct orbital ordering)
    noise = 0.0001
    
    # 4. Construct string
    atom_str = (
        f"C -{x_C} -{y_C} 0; C {x_C} -{y_C} 0; "
        f"C -{x_C} {y_C} 0; C {x_C} {y_C} 0; "
        # Symmetry breaking on first Hydrogen
        f"H -{x_C+delta+noise} -{y_C+delta+noise} {noise}; " 
        f"H {x_C+delta} -{y_C+delta} 0; "
        f"H -{x_C+delta} {y_C+delta} 0; "
        f"H {x_C+delta} {y_C+delta} 0"
    )
    
    return atom_str

if __name__ == "__main__":
    print("--- Testing C4H4 Geometry (with noise) ---")
    print(get_c4h4_geometry(0.0))
