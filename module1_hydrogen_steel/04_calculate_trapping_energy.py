
# Insert total energies obtained from
# consistent, converged DFT calculations.

E_defect_H = -100.0
E_defect = -98.0

E_bulk_H = -101.0
E_bulk = -99.5

E_trap = (
    E_defect_H
    - E_defect
    - E_bulk_H
    + E_bulk
)

print("Hydrogen trapping energy:", E_trap)
print("Energy unit: eV")
