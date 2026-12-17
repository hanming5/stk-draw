from dash import html
import dash_mantine_components as dmc

from components.stk_molecule.menu import mol_menu
from components.stk_molecule.view import mol_view


mol_card = dmc.Card(
    [
        dmc.LoadingOverlay(
            visible=True,
            id="mol-loading-overlay",
            overlayProps={"blur": 2},
            zIndex=10,
        ),
        html.Div(mol_menu, className="menu-card-header"),
        dmc.CardSection(
            children=[
                html.Div(
                    [
                        # Filled by build_mol
                        html.Div(id="mol-alert"),
                        dmc.FloatingTooltip(
                            label="",
                            id="mol-view-tooltip",
                            disabled=True,
                            multiline=True,
                            offset=15,
                            boxWrapperProps={"w": "100%", "flex": "1 1 0", "mih": 0},
                            children=mol_view,
                        ),
                    ],
                    className="view-with-alert",
                ),
            ],
            p="md",
            style={"flex": 1, "minHeight": 0},
        ),
    ],
    id="mol-card",
    withBorder=True,
    padding=0,
)
