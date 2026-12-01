
from ase.build import bulk, make_supercell
from ase.io import write

# Create BCC iron unit cell
iron = bulk("Fe", "bcc", a=2.866)

# Create a 2x2x2 supercell
iron_supercell = make_supercell(
    iron,
    [[2, 0, 0],
     [0, 2, 0],
     [0, 0, 2]]
)

# Save structure
write(
    "iron_bcc_supercell.xyz",
    iron_supercell
)

print("Number of Fe atoms:",
      len(iron_supercell))
