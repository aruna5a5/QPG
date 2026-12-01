
from ase.io import read, write

iron = read("iron_bcc_supercell.xyz")

# Remove one central Fe atom as a
# simple vacancy-model demonstration.
center = iron.get_center_of_mass()

distances = iron.get_distances(
    0,
    range(len(iron)),
    mic=True
)

# Select an interior atom for removal
position = iron.positions
target = len(iron) // 2

iron_vacancy = iron.copy()
del iron_vacancy[target]

write(
    "iron_vacancy.xyz",
    iron_vacancy
)

print("Vacancy structure created")
