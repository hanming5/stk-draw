"""
Config
======


Initial display settings shared by the layout and callbacks.
"""

# Tube and sphere radii of each view, and how much one button press changes them.
GRAPH_RADII = {"tube": 0.05, "sphere": 0.15, "step": 0.01}
MOL_RADII = {"tube": 0.15, "sphere": 0.45, "step": 0.03}

# Mesh state resolution for spheres and number of sides for tubes
THETA_RESOLUTION = 30
PHI_RESOLUTION = 30
N_SIDES = 30

# Vertex colors of the topology graph, assigned in order to new vertex types
# and (bottom to top, by position in the list) to building blocks without a
# set color
DEFAULT_PALETTE = (
    (31, 119, 180),
    (255, 127, 14),
    (44, 160, 44),
    (214, 39, 40),
    (148, 103, 189),
    (140, 86, 75),
    (227, 119, 194),
    (127, 127, 127),
    (188, 189, 34),
    (23, 190, 207),
)

# Topology graph edges (VTK's default actor color)
EDGE_COLOR = (255, 255, 255)

# Vertices without a building block when coloring by building block
# assignment (same as edge color)
UNASSIGNED_COLOR = EDGE_COLOR

# Values of the topology graph's color mode segmented control
COLOR_MODE_VERTEX_TYPE = "vertex_type"
COLOR_MODE_BB = "building_block"
