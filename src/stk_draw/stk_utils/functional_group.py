"""
Functional Group
================


Convert stk functional groups to and from the dictionaries in a molecule's
"functional_groups" list (see stk_dict).

    {"type": str, "atoms": list[int], "bonders": list[int],
     "deleters": list[int], "placers": list[int]}

Bond orders of the functional groups in constructed molecules.

``"type"`` is the name of the stk functional group class. stk picks the order
of a new bond from the types of the two functional groups that make it.
Dictionaries saved without a type are generic.
"""

import stk
from stk._internal.reactions.dative_reaction.utilities import is_metal

from utils.text import class_name_text


GENERIC_TYPE = "GenericFunctionalGroup"

# Type name -> class
# Each class stands in for the stk class of the same name, which can't be made
# from a dictionary (each takes different arguments, e.g. nitrogen, hydrogen1)
FUNCTIONAL_GROUP_TYPES = {
    GENERIC_TYPE: stk.GenericFunctionalGroup,
    **{
        name: type(name, (stk.GenericFunctionalGroup,), {})
        for name in (
            "Alcohol",
            "Aldehyde",
            "Alkene",
            "Alkyne",
            "Amide",
            "BoronicAcid",
            "Bromo",
            "CarboxylicAcid",
            "Dibromo",
            "Difluoro",
            "Diol",
            "Fluoro",
            "Iodo",
            "PrimaryAmino",
            "Pyridyl",  # only in stk-draw, not an stk class
            "SecondaryAmino",
            "SingleAtom",
            "Thioacid",
            "Thiol",
        )
    },
}

# For stk.GenericReactionFactory. Pairs not listed make single bonds.
# The stk defaults for amides are left out currently
BOND_ORDERS = {
    frozenset(FUNCTIONAL_GROUP_TYPES[name] for name in names): order
    for names, order in (
        (("PrimaryAmino", "Aldehyde"), 2),
        (("Alkene",), 2),
        (("Alkyne",), 2),
        # Dative metal-ligand bonds
        *(
            (("SingleAtom", name), 9)
            for name in FUNCTIONAL_GROUP_TYPES
            if name != "SingleAtom"
        ),
    )
}


def fg_type_label(data: dict) -> str:
    """
    Get the type of a functional group dictionary for display
    (e.g. "Primary amino").
    """
    name = data.get("type") or GENERIC_TYPE
    if name == GENERIC_TYPE:
        return "Generic"
    return class_name_text(name)


def fg_to_dict(fg: stk.GenericFunctionalGroup) -> dict:
    """
    Get a dictionary version of an stk functional group.
    """
    name = type(fg).__name__
    return {
        "type": name if name in FUNCTIONAL_GROUP_TYPES else GENERIC_TYPE,
        "atoms": list(fg.get_atom_ids()),
        "bonders": list(fg.get_bonder_ids()),
        "deleters": list(fg.get_deleter_ids()),
        "placers": list(fg.get_placer_ids()),
    }


def fg_from_dict(
    data: dict, atoms: dict[int, stk.Atom]
) -> stk.GenericFunctionalGroup:
    """
    Get an stk functional group from a dictionary and the atoms of its
    molecule (atom id -> atom).
    """
    fg_type = data.get("type")
    bonders = [atoms[id] for id in data["bonders"]]
    if fg_type == "SingleAtom" and not all(is_metal(atom) for atom in bonders):
        fg_type = GENERIC_TYPE  # only metals make dative bonds
    fg_class = FUNCTIONAL_GROUP_TYPES.get(fg_type, stk.GenericFunctionalGroup)
    return fg_class(
        atoms=[atoms[id] for id in data["atoms"]],
        bonders=bonders,
        deleters=[atoms[id] for id in data["deleters"]],
        placers=[atoms[id] for id in data["placers"]],
    )
