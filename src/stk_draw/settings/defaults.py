"""
Defaults
========


The topology graph and building blocks the app opens with.
"""

import stk

from stk_utils.stk_dict import mol_to_dict
from topology_graph.topology_graph import TopologyGraph


# stk FourPlusSix cage
_default_graph = TopologyGraph.from_stk_code(
    "four_plus_six", "cage", stk.cage.FourPlusSix
)
DEFAULT_GRAPH = _default_graph.to_dict()

_tfb = stk.BuildingBlock(
    smiles='O=Cc1cc(C=O)cc(C=O)c1',
    functional_groups=[stk.AldehydeFactory()],
)

_chda = stk.BuildingBlock(
    smiles='NC1CCCCC1N',
    functional_groups=[stk.PrimaryAminoFactory()],
)

_iron_atom = stk.BuildingBlock(
    smiles='[Fe+2]',
    functional_groups=(
        stk.SingleAtom(stk.Fe(0, charge=2))
        for i in range(6)
    ),
    position_matrix=[[0, 0, 0]],
)

_complex_bb = bb2 = stk.BuildingBlock(
    smiles='C1=NC(C=NBr)=CC=C1',
    functional_groups=[
        stk.SmartsFunctionalGroupFactory(
            smarts='[#6]~[#7X2]~[#35]',
            bonders=(1, ),
            deleters=(),
        ),
        stk.SmartsFunctionalGroupFactory(
            smarts='[#6]~[#7X2]~[#6]',
            bonders=(1, ),
            deleters=(),
        ),
    ],
)

_iron_oct_delta = stk.ConstructedMolecule(
    topology_graph=stk.metal_complex.OctahedralDelta(
        metals=_iron_atom,
        ligands=_complex_bb,
        optimizer=stk.MCHammer(),
    ),
)

_iron_oct_delta = stk.BuildingBlock.init_from_molecule(
    molecule=_iron_oct_delta,
    functional_groups=[stk.BromoFactory()],
)

_bp = stk.BuildingBlock(
    smiles=(
        'C1=CC(=CC=C1C2=CC=C(C=C2)Br)Br'
    ),
    functional_groups=[stk.BromoFactory()],
)

# Building blocks of DEFAULT_GRAPH
DEFAULT_BBS = [
    {"name": "TFB", "mol": mol_to_dict(_tfb), "active": True, "source": "editor"},
    {"name": "CHDA", "mol": mol_to_dict(_chda), "active": True, "source": "editor"},
    {"name": "iron_oct_delta", "mol": mol_to_dict(_iron_oct_delta), "active": False, "source": "file"},
    {"name": "BP", "mol": mol_to_dict(_bp), "active": False, "source": "editor"},
]
