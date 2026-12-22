#!/usr/bin/env python3
"""Write all CP2K inputs of the test set "constraints together with a barostat".

Every combination of
  ensemble   NPE_F, NPE_I, NPT_F, NPT_I, NPT_IA, MSST, MSST_DAMPED
  system     32 rigid water (G3X3), 64 rigid water (G3X3), 64 rigid ammonia (G4X6),
             32 rigid N2 (COLLECTIVE distance constraint), 32 flexible water (control, no constraint)
  cell       orthorhombic, triclinic (MSST and MSST_DAMPED only orthorhombic: this integrator
             changes only the xx element of the cell matrix)
  SHAKE_TOLERANCE  default (1.0E-6), 1.0E-10 (constrained systems only)
is written to inputs/<case>.inp. Each input is later run on 1 and on 2 MPI ranks (run_all.sh).
Usage: python3 make_inputs.py
"""
import math
import os

BOHR = 0.529177210903  # angstrom
STEPS = 400
ENSEMBLES = ["NPE_F", "NPE_I", "NPT_F", "NPT_I", "NPT_IA", "MSST", "MSST_DAMPED"]
UNIAXIAL = ["MSST", "MSST_DAMPED"]
# the triclinic cell is the orthorhombic one sheared with this matrix (cell angles 86.6, 88.1, 86.6 deg)
SHEAR = [[1.0, 0.06, 0.03], [0.0, 1.0, 0.06], [0.0, 0.0, 1.0]]
HERE = os.path.dirname(os.path.abspath(__file__))


def matvec(m, v):
    return [sum(m[i][j] * v[j] for j in range(3)) for i in range(3)]


def dist(a, b):
    return math.sqrt(sum((a[k] - b[k]) ** 2 for k in range(3)))


def make_rigid(mol, pairs):
    """Move the atoms of one molecule until every pair (i, j, d) has the distance d."""
    for _ in range(10000):
        worst = 0.0
        for i, j, d in pairs:
            r = dist(mol[i], mol[j])
            worst = max(worst, abs(r - d))
            shift = 0.5 * (r - d) / r
            for k in range(3):
                delta = shift * (mol[i][k] - mol[j][k])
                mol[i][k] -= delta
                mol[j][k] += delta
        if worst < 1.0e-13:
            return mol
    raise RuntimeError("molecule could not be made rigid")


def read_water():
    lines = open(os.path.join(HERE, "start_structures", "water_32.xyz")).read().split("\n")[2:98]
    atoms = [(l.split()[0], [float(x) for x in l.split()[1:4]]) for l in lines]
    return [atoms[i:i + 3] for i in range(0, 96, 3)]


def read_ammonia():
    atoms = []
    for l in open(os.path.join(HERE, "start_structures", "ammonia_64.pdb")):
        if l.startswith("ATOM"):
            atoms.append((l[12:16].strip(), [float(l[30:38]), float(l[38:46]), float(l[46:54])]))
    return [atoms[i:i + 4] for i in range(0, 256, 4)]


def nitrogen_crystal(a, ncell, bond):
    """alpha-N2 (Pa-3): fcc lattice, the molecules point along the four body diagonals."""
    sites = [((0.0, 0.0, 0.0), (1, 1, 1)), ((0.5, 0.5, 0.0), (1, -1, -1)),
             ((0.5, 0.0, 0.5), (-1, -1, 1)), ((0.0, 0.5, 0.5), (-1, 1, -1))]
    mols = []
    for ix in range(ncell):
        for iy in range(ncell):
            for iz in range(ncell):
                for frac, axis in sites:
                    centre = [a * (frac[0] + ix), a * (frac[1] + iy), a * (frac[2] + iz)]
                    half = [0.5 * bond * c / math.sqrt(3.0) for c in axis]
                    mols.append([("N", [centre[k] - half[k] for k in range(3)]),
                                 ("N", [centre[k] + half[k] for k in range(3)])])
    return mols


def rigid_copy(mols, pairs):
    out = []
    for mol in mols:
        pos = make_rigid([list(p) for _, p in mol], pairs)
        out.append([(mol[i][0], pos[i]) for i in range(len(mol))])
    return out


def replicate_x(mols, length):
    return mols + [[(n, [p[0] + length, p[1], p[2]]) for n, p in mol] for mol in mols]


def shear_molecules(mols):
    """Translate every molecule as a whole so that its first atom follows the shear of the cell."""
    out = []
    for mol in mols:
        first = mol[0][1]
        new_first = matvec(SHEAR, first)
        shift = [new_first[k] - first[k] for k in range(3)]
        out.append([(n, [p[k] + shift[k] for k in range(3)]) for n, p in mol])
    return out


def cell_block(abc, triclinic):
    if not triclinic:
        return "    &CELL\n      ABC %.6f %.6f %.6f\n    &END CELL\n" % tuple(abc)
    vectors = [matvec(SHEAR, [abc[0], 0.0, 0.0]), matvec(SHEAR, [0.0, abc[1], 0.0]),
               matvec(SHEAR, [0.0, 0.0, abc[2]])]
    text = "    &CELL\n"
    for name, v in zip("ABC", vectors):
        text += "      %s %.10f %.10f %.10f\n" % (name, v[0], v[1], v[2])
    return text + "    &END CELL\n"


def coord_block(mols, molname):
    text = "    &COORD\n"
    for mol in mols:
        for name, p in mol:
            text += "      %-4s %18.12f %18.12f %18.12f  %s\n" % (name, p[0], p[1], p[2], molname)
    return text + "    &END COORD\n"


WATER_NONBONDED = """      &CHARGE
        ATOM O
        CHARGE -0.8476
      &END CHARGE
      &CHARGE
        ATOM H
        CHARGE 0.4238
      &END CHARGE
      &NONBONDED
        &LENNARD-JONES
          ATOMS O O
          EPSILON 78.198
          RCUT 11.4
          SIGMA 3.166
        &END LENNARD-JONES
        &LENNARD-JONES
          ATOMS O H
          EPSILON 0.0
          RCUT 11.4
          SIGMA 3.6705
        &END LENNARD-JONES
        &LENNARD-JONES
          ATOMS H H
          EPSILON 0.0
          RCUT 11.4
          SIGMA 3.30523
        &END LENNARD-JONES
      &END NONBONDED
"""
WATER_EWALD = """    &POISSON
      &EWALD
        ALPHA .5
        EWALD_TYPE spme
        GMAX 21
        O_SPLINE 6
      &END EWALD
    &END POISSON
"""
WATER_RIGID_FF = """    &FORCEFIELD
      &BEND
        ATOMS H O H
        K 0.
        THETA0 1.8
      &END BEND
      &BOND
        ATOMS O H
        K 0.
        R0 1.8
      &END BOND
""" + WATER_NONBONDED + "    &END FORCEFIELD\n" + WATER_EWALD
# flexible SPC/Fw-like water (Wu, Tepper, Voth, J. Chem. Phys. 124, 024503 (2006)), energy K (x - x0)^2
WATER_FLEXIBLE_FF = """    &FORCEFIELD
      &BEND
        ATOMS H O H
        K [kcalmol*rad^-2] 37.95
        THETA0 [deg] 113.24
      &END BEND
      &BOND
        ATOMS O H
        K [kcalmol*angstrom^-2] 529.581
        R0 [angstrom] 1.012
      &END BOND
""" + WATER_NONBONDED + "    &END FORCEFIELD\n" + WATER_EWALD
AMMONIA_FF = """    &FORCEFIELD
      PARMTYPE CHM
      PARM_FILE_NAME ../start_structures/charmm.pot
      &CHARGE
        ATOM NH3
        CHARGE -1.14
      &END CHARGE
      &CHARGE
        ATOM HC
        CHARGE 0.38
      &END CHARGE
      &SPLINE
        RCUT_NB 6.9
      &END SPLINE
    &END FORCEFIELD
    &POISSON
      &EWALD
        ALPHA .5
        EWALD_TYPE ewald
        GMAX 21
      &END EWALD
    &END POISSON
"""
NITROGEN_FF = """    &FORCEFIELD
      &BOND
        ATOMS N N
        K 0.
        R0 2.0
      &END BOND
      &CHARGE
        ATOM N
        CHARGE 0.0
      &END CHARGE
      &NONBONDED
        &LENNARD-JONES
          ATOMS N N
          EPSILON 36.0
          RCUT 5.6
          SIGMA 3.31
        &END LENNARD-JONES
      &END NONBONDED
    &END FORCEFIELD
    &POISSON
      &EWALD
        EWALD_TYPE none
      &END EWALD
    &END POISSON
"""

D_OH = 1.0  # angstrom, SPC/E
D_HH = 2.0 * math.sin(math.radians(109.47 / 2.0))
D_NH = 1.9275 * BOHR  # as in tests/Fist/regtest-3/nh3_4x6_npt.inp
D_HH_AMMONIA = 3.1483 * BOHR
D_NN = 1.10
WATER_G3X3 = """    &G3X3
      ATOMS 1 2 3
      DISTANCES %.10f %.10f %.10f
      MOLECULE 1
    &END G3X3
""" % (D_OH / BOHR, D_OH / BOHR, D_HH / BOHR)
AMMONIA_G4X6 = """    &G4X6
      ATOMS 1 2 3 4
      DISTANCES 1.9275 1.9275 1.9275 3.1483 3.1483 3.1483
      MOLECULE 1
    &END G4X6
"""
NITROGEN_COLLECTIVE = """    &COLLECTIVE
      COLVAR 1
      MOLECULE 1
      TARGET %.10f
    &END COLLECTIVE
""" % (D_NN / BOHR)
NITROGEN_COLVAR = """    &COLVAR
      &DISTANCE
        ATOMS 1 2
      &END DISTANCE
    &END COLVAR
"""
AMMONIA_KINDS = """    &KIND NH3
      ELEMENT N
    &END KIND
    &KIND HC
      ELEMENT H
    &END KIND
"""


def systems():
    water = read_water()
    water_pairs = [(0, 1, D_OH), (0, 2, D_OH), (1, 2, D_HH)]
    rigid_water = rigid_copy(water, water_pairs)
    ammonia_pairs = [(0, 1, D_NH), (0, 2, D_NH), (0, 3, D_NH),
                     (1, 2, D_HH_AMMONIA), (1, 3, D_HH_AMMONIA), (2, 3, D_HH_AMMONIA)]
    return [
        dict(name="water32_g3x3", mols=rigid_water, molname="H2O", abc=[9.865] * 3, ff=WATER_RIGID_FF,
             constraint=WATER_G3X3, subsys_extra="", temperature=300.0, timestep=2.0, pairs=water_pairs),
        dict(name="water64_g3x3", mols=replicate_x(rigid_water, 9.865), molname="H2O",
             abc=[19.73, 9.865, 9.865], ff=WATER_RIGID_FF, constraint=WATER_G3X3, subsys_extra="",
             temperature=300.0, timestep=2.0, pairs=water_pairs),
        dict(name="ammonia64_g4x6", mols=rigid_copy(read_ammonia(), ammonia_pairs), molname="NH3",
             abc=[13.858] * 3, ff=AMMONIA_FF, constraint=AMMONIA_G4X6, subsys_extra=AMMONIA_KINDS,
             temperature=298.0, timestep=2.0, pairs=ammonia_pairs),
        dict(name="nitrogen32_collective", mols=nitrogen_crystal(5.66, 2, D_NN), molname="N2",
             abc=[11.32] * 3, ff=NITROGEN_FF, constraint=NITROGEN_COLLECTIVE, subsys_extra=NITROGEN_COLVAR,
             temperature=40.0, timestep=2.0, pairs=[(0, 1, D_NN)]),
        dict(name="water32_flexible", mols=rigid_water, molname="H2O", abc=[9.865] * 3,
             ff=WATER_FLEXIBLE_FF, constraint=None, subsys_extra="", temperature=300.0, timestep=0.25,
             pairs=[]),
    ]


def md_block(ensemble, temperature, timestep):
    text = "  &MD\n    ENSEMBLE %s\n    STEPS %d\n    TEMPERATURE %.1f\n    TIMESTEP %.2f\n" % (
        ensemble, STEPS, temperature, timestep)
    if ensemble in UNIAXIAL:
        text += "    &BAROSTAT\n    &END BAROSTAT\n    &MSST\n      CMASS 1.0E7\n"
        if ensemble == "MSST_DAMPED":
            text += "      GAMMA 0.01\n"
        text += "      PRESSURE 2000.0\n      V_SHOCK 500.0\n    &END MSST\n"
    else:
        text += "    &BAROSTAT\n      PRESSURE 1.0\n      TIMECON 300\n    &END BAROSTAT\n"
    if ensemble.startswith("NPT"):
        text += "    &THERMOSTAT\n      REGION GLOBAL\n      &CSVR\n        TIMECON 100\n      &END CSVR\n"
        text += "    &END THERMOSTAT\n"
    text += """    &PRINT
      &ENERGY
        &EACH
          MD 5
        &END EACH
      &END ENERGY
      &PROGRAM_RUN_INFO
        &EACH
          MD 100
        &END EACH
      &END PROGRAM_RUN_INFO
    &END PRINT
"""
    return text + "  &END MD\n"


def write_input(system, ensemble, triclinic, shake_tolerance):
    case = "%s__%s__%s" % (system["name"], ensemble, "triclinic" if triclinic else "orthorhombic")
    if system["constraint"]:
        case += "__shake_%s" % (shake_tolerance if shake_tolerance else "default")
    text = "&GLOBAL\n  PRINT_LEVEL LOW\n  PROJECT %s\n  RUN_TYPE MD\n&END GLOBAL\n\n&MOTION\n" % case
    if system["constraint"]:
        text += "  &CONSTRAINT\n    CONSTRAINT_INIT T\n"
        if shake_tolerance:
            text += "    SHAKE_TOLERANCE %s\n" % shake_tolerance
        text += system["constraint"] + "  &END CONSTRAINT\n"
    text += md_block(ensemble, system["temperature"], system["timestep"])
    text += """  &PRINT
    &RESTART OFF
    &END RESTART
    &RESTART_HISTORY OFF
    &END RESTART_HISTORY
    &TRAJECTORY
      &EACH
        MD 20
      &END EACH
    &END TRAJECTORY
  &END PRINT
&END MOTION

&FORCE_EVAL
  METHOD FIST
  STRESS_TENSOR ANALYTICAL
  &MM
"""
    text += system["ff"] + "  &END MM\n  &SUBSYS\n"
    mols = shear_molecules(system["mols"]) if triclinic else system["mols"]
    text += cell_block(system["abc"], triclinic) + system["subsys_extra"] + coord_block(mols, system["molname"])
    text += "  &END SUBSYS\n&END FORCE_EVAL\n"
    with open(os.path.join(HERE, "inputs", case + ".inp"), "w") as f:
        f.write(text)
    return case


def main():
    os.makedirs(os.path.join(HERE, "inputs"), exist_ok=True)
    cases = []
    for system in systems():
        for ensemble in ENSEMBLES:
            for triclinic in (False, True):
                if triclinic and ensemble in UNIAXIAL:
                    continue
                for shake_tolerance in ((None, "1.0E-10") if system["constraint"] else (None,)):
                    cases.append(write_input(system, ensemble, triclinic, shake_tolerance))
    with open(os.path.join(HERE, "inputs", "cases.txt"), "w") as f:
        f.write("\n".join(cases) + "\n")
    print("%d inputs, %d runs (1 and 2 MPI ranks)" % (len(cases), 2 * len(cases)))


if __name__ == "__main__":
    main()
