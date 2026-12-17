from dash import dcc, html

from settings.defaults import DEFAULT_BBS


bb_stores = html.Div(
    id="bb-stores",
    children=[
        dcc.Store(id="bbs", data=DEFAULT_BBS, storage_type="local"),
        # Building block name -> [r, g, b] set by the user (see
        # stk_utils.building_blocks.bb_colors for the defaults)
        dcc.Store(id="bb-colors", data={}, storage_type="local"),
        # [r, g, b] of unassigned vertices set by the user (None for the default)
        dcc.Store(id="bb-unassigned-color", data=None, storage_type="local"),
        dcc.Store(id="bb-selected", data=""),
        dcc.Store(id="bb-random-seed", data=0),
        dcc.Store(id="bb-rendered-atomlite", data=None),
        dcc.Store(id="bb-selected-atoms", data=None),
        # Set by assets/vtk_utils.js once the view has finished mounting
        dcc.Store(id="bb-view-settled"),
    ],
)
