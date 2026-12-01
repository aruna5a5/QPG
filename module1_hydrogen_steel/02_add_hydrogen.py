
from ase.io import read, write
from ase import Atom

iron = read("iron_bcc_supercell.xyz")

# Illustrative interstitial position.
# A crystallographic site search should be
# performed before production calculations.
cell = iron.cell

hydrogen_position = iron.get_center_of_mass()

hydrogen_position += [0.5, 0.5, 0.5]

iron_hydrogen = iron.copy()

iron_hydrogen.append(
    Atom("H", position=hydrogen_position)
)

write(
    "iron_with_hydrogen.xyz",
    iron_hydrogen
)

print("Fe-H model created")
