# All test cases: constraints together with a barostat

Made by `make_table.py`. dE = largest deviation of the conserved quantity from its value at step 0 during the 400 MD steps, in meV per atom (limit 0.5). dd = largest deviation of a constrained distance from its constraint value in all printed frames, in angstrom (limit 1e-05).

## Counts

| systems | ensemble | runs | current CP2K master: right | hangs | aborts | wrong | first pull request (NPE_F, NPE_I): right | hangs | aborts | wrong | both pull requests (also MSST, MSST_DAMPED): right | hangs | aborts | wrong |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| constrained | NPE_F | 32 | 0 | 16 | 16 | 0 | 32 | 0 | 0 | 0 | 32 | 0 | 0 | 0 |
| constrained | NPE_I | 32 | 0 | 19 | 13 | 0 | 32 | 0 | 0 | 0 | 32 | 0 | 0 | 0 |
| constrained | NPT_F | 32 | 32 | 0 | 0 | 0 | 32 | 0 | 0 | 0 | 32 | 0 | 0 | 0 |
| constrained | NPT_I | 32 | 32 | 0 | 0 | 0 | 32 | 0 | 0 | 0 | 32 | 0 | 0 | 0 |
| constrained | NPT_IA | 32 | 32 | 0 | 0 | 0 | 32 | 0 | 0 | 0 | 32 | 0 | 0 | 0 |
| constrained | MSST | 16 | 0 | 10 | 4 | 2 | 0 | 12 | 0 | 4 | 16 | 0 | 0 | 0 |
| constrained | MSST_DAMPED | 16 | 0 | 12 | 2 | 2 | 0 | 4 | 8 | 4 | 16 | 0 | 0 | 0 |
| flexible (control) | NPE_F | 4 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| flexible (control) | NPE_I | 4 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| flexible (control) | NPT_F | 4 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| flexible (control) | NPT_I | 4 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| flexible (control) | NPT_IA | 4 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| flexible (control) | MSST | 2 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| flexible (control) | MSST_DAMPED | 2 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |

- constrained runs, current CP2K master: 35 aborts, 57 hangs, 96 right, 4 wrong of 192
- constrained runs, first pull request (NPE_F, NPE_I): 8 aborts, 16 hangs, 160 right, 8 wrong of 192
- constrained runs, both pull requests (also MSST, MSST_DAMPED): 192 right of 192
- flexible (control) runs, current CP2K master: 24 right of 24
- flexible (control) runs, first pull request (NPE_F, NPE_I): 24 right of 24
- flexible (control) runs, both pull requests (also MSST, MSST_DAMPED): 24 right of 24

## All runs

| case | MPI ranks | current CP2K master | dE | dd | first pull request (NPE_F, NPE_I) | dE | dd | both pull requests (also MSST, MSST_DAMPED) | dE | dd |
|---|---|---|---|---|---|---|---|---|---|---|
| water32_g3x3__NPE_F__orthorhombic__shake_default | 1 | hangs (in MD step 1) |  |  | right | 0.072 | 7.3e-09 | right | 0.072 | 7.3e-09 |
| water32_g3x3__NPE_F__orthorhombic__shake_default | 2 | hangs (in MD step 1) |  |  | right | 0.072 | 7.3e-09 | right | 0.072 | 7.3e-09 |
| water32_g3x3__NPE_F__orthorhombic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | right | 0.072 | 7.3e-09 | right | 0.072 | 7.3e-09 |
| water32_g3x3__NPE_F__orthorhombic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | right | 0.072 | 7.3e-09 | right | 0.072 | 7.3e-09 |
| water32_g3x3__NPE_F__triclinic__shake_default | 1 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.049 | 7.3e-09 | right | 0.049 | 7.3e-09 |
| water32_g3x3__NPE_F__triclinic__shake_default | 2 | hangs (in MD step 1) |  |  | right | 0.049 | 7.3e-09 | right | 0.049 | 7.3e-09 |
| water32_g3x3__NPE_F__triclinic__shake_1.0E-10 | 1 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.049 | 7.3e-09 | right | 0.049 | 7.3e-09 |
| water32_g3x3__NPE_F__triclinic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | right | 0.049 | 7.3e-09 | right | 0.049 | 7.3e-09 |
| water32_g3x3__NPE_I__orthorhombic__shake_default | 1 | hangs (in MD step 1) |  |  | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water32_g3x3__NPE_I__orthorhombic__shake_default | 2 | hangs (in MD step 1) |  |  | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water32_g3x3__NPE_I__orthorhombic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water32_g3x3__NPE_I__orthorhombic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water32_g3x3__NPE_I__triclinic__shake_default | 1 | hangs (in MD step 1) |  |  | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 |
| water32_g3x3__NPE_I__triclinic__shake_default | 2 | hangs (in MD step 1) |  |  | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 |
| water32_g3x3__NPE_I__triclinic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 |
| water32_g3x3__NPE_I__triclinic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 |
| water32_g3x3__NPT_F__orthorhombic__shake_default | 1 | right | 0.067 | 7.3e-09 | right | 0.067 | 7.3e-09 | right | 0.067 | 7.3e-09 |
| water32_g3x3__NPT_F__orthorhombic__shake_default | 2 | right | 0.067 | 7.3e-09 | right | 0.067 | 7.3e-09 | right | 0.067 | 7.3e-09 |
| water32_g3x3__NPT_F__orthorhombic__shake_1.0E-10 | 1 | right | 0.067 | 7.3e-09 | right | 0.067 | 7.3e-09 | right | 0.067 | 7.3e-09 |
| water32_g3x3__NPT_F__orthorhombic__shake_1.0E-10 | 2 | right | 0.067 | 7.3e-09 | right | 0.067 | 7.3e-09 | right | 0.067 | 7.3e-09 |
| water32_g3x3__NPT_F__triclinic__shake_default | 1 | right | 0.071 | 7.3e-09 | right | 0.071 | 7.3e-09 | right | 0.071 | 7.3e-09 |
| water32_g3x3__NPT_F__triclinic__shake_default | 2 | right | 0.071 | 7.3e-09 | right | 0.071 | 7.3e-09 | right | 0.071 | 7.3e-09 |
| water32_g3x3__NPT_F__triclinic__shake_1.0E-10 | 1 | right | 0.071 | 7.3e-09 | right | 0.071 | 7.3e-09 | right | 0.071 | 7.3e-09 |
| water32_g3x3__NPT_F__triclinic__shake_1.0E-10 | 2 | right | 0.071 | 7.3e-09 | right | 0.071 | 7.3e-09 | right | 0.071 | 7.3e-09 |
| water32_g3x3__NPT_I__orthorhombic__shake_default | 1 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 |
| water32_g3x3__NPT_I__orthorhombic__shake_default | 2 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 |
| water32_g3x3__NPT_I__orthorhombic__shake_1.0E-10 | 1 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 |
| water32_g3x3__NPT_I__orthorhombic__shake_1.0E-10 | 2 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 |
| water32_g3x3__NPT_I__triclinic__shake_default | 1 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water32_g3x3__NPT_I__triclinic__shake_default | 2 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water32_g3x3__NPT_I__triclinic__shake_1.0E-10 | 1 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water32_g3x3__NPT_I__triclinic__shake_1.0E-10 | 2 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water32_g3x3__NPT_IA__orthorhombic__shake_default | 1 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 |
| water32_g3x3__NPT_IA__orthorhombic__shake_default | 2 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 |
| water32_g3x3__NPT_IA__orthorhombic__shake_1.0E-10 | 1 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 |
| water32_g3x3__NPT_IA__orthorhombic__shake_1.0E-10 | 2 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 | right | 0.055 | 7.3e-09 |
| water32_g3x3__NPT_IA__triclinic__shake_default | 1 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water32_g3x3__NPT_IA__triclinic__shake_default | 2 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water32_g3x3__NPT_IA__triclinic__shake_1.0E-10 | 1 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water32_g3x3__NPT_IA__triclinic__shake_1.0E-10 | 2 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water32_g3x3__MSST__orthorhombic__shake_default | 1 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.094 | 7.3e-09 |
| water32_g3x3__MSST__orthorhombic__shake_default | 2 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.094 | 7.3e-09 |
| water32_g3x3__MSST__orthorhombic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.094 | 7.3e-09 |
| water32_g3x3__MSST__orthorhombic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.094 | 7.3e-09 |
| water32_g3x3__MSST_DAMPED__orthorhombic__shake_default | 1 | hangs (in MD step 1) |  |  | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.064 | 7.3e-09 |
| water32_g3x3__MSST_DAMPED__orthorhombic__shake_default | 2 | hangs (in MD step 1) |  |  | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.064 | 7.3e-09 |
| water32_g3x3__MSST_DAMPED__orthorhombic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.064 | 7.3e-09 |
| water32_g3x3__MSST_DAMPED__orthorhombic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.064 | 7.3e-09 |
| water64_g3x3__NPE_F__orthorhombic__shake_default | 1 | hangs (in MD step 1) |  |  | right | 0.049 | 7.3e-09 | right | 0.049 | 7.3e-09 |
| water64_g3x3__NPE_F__orthorhombic__shake_default | 2 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.049 | 7.3e-09 | right | 0.049 | 7.3e-09 |
| water64_g3x3__NPE_F__orthorhombic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | right | 0.049 | 7.3e-09 | right | 0.049 | 7.3e-09 |
| water64_g3x3__NPE_F__orthorhombic__shake_1.0E-10 | 2 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.049 | 7.3e-09 | right | 0.049 | 7.3e-09 |
| water64_g3x3__NPE_F__triclinic__shake_default | 1 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.043 | 7.3e-09 | right | 0.043 | 7.3e-09 |
| water64_g3x3__NPE_F__triclinic__shake_default | 2 | hangs (in MD step 1) |  |  | right | 0.043 | 7.3e-09 | right | 0.043 | 7.3e-09 |
| water64_g3x3__NPE_F__triclinic__shake_1.0E-10 | 1 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.043 | 7.3e-09 | right | 0.043 | 7.3e-09 |
| water64_g3x3__NPE_F__triclinic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | right | 0.043 | 7.3e-09 | right | 0.043 | 7.3e-09 |
| water64_g3x3__NPE_I__orthorhombic__shake_default | 1 | hangs (in MD step 1) |  |  | right | 0.052 | 7.3e-09 | right | 0.052 | 7.3e-09 |
| water64_g3x3__NPE_I__orthorhombic__shake_default | 2 | hangs (in MD step 1) |  |  | right | 0.052 | 7.3e-09 | right | 0.052 | 7.3e-09 |
| water64_g3x3__NPE_I__orthorhombic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | right | 0.052 | 7.3e-09 | right | 0.052 | 7.3e-09 |
| water64_g3x3__NPE_I__orthorhombic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | right | 0.052 | 7.3e-09 | right | 0.052 | 7.3e-09 |
| water64_g3x3__NPE_I__triclinic__shake_default | 1 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water64_g3x3__NPE_I__triclinic__shake_default | 2 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water64_g3x3__NPE_I__triclinic__shake_1.0E-10 | 1 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water64_g3x3__NPE_I__triclinic__shake_1.0E-10 | 2 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.046 | 7.3e-09 | right | 0.046 | 7.3e-09 |
| water64_g3x3__NPT_F__orthorhombic__shake_default | 1 | right | 0.048 | 7.3e-09 | right | 0.048 | 7.3e-09 | right | 0.048 | 7.3e-09 |
| water64_g3x3__NPT_F__orthorhombic__shake_default | 2 | right | 0.048 | 7.3e-09 | right | 0.048 | 7.3e-09 | right | 0.048 | 7.3e-09 |
| water64_g3x3__NPT_F__orthorhombic__shake_1.0E-10 | 1 | right | 0.048 | 7.3e-09 | right | 0.048 | 7.3e-09 | right | 0.048 | 7.3e-09 |
| water64_g3x3__NPT_F__orthorhombic__shake_1.0E-10 | 2 | right | 0.048 | 7.3e-09 | right | 0.048 | 7.3e-09 | right | 0.048 | 7.3e-09 |
| water64_g3x3__NPT_F__triclinic__shake_default | 1 | right | 0.036 | 7.3e-09 | right | 0.036 | 7.3e-09 | right | 0.036 | 7.3e-09 |
| water64_g3x3__NPT_F__triclinic__shake_default | 2 | right | 0.036 | 7.3e-09 | right | 0.036 | 7.3e-09 | right | 0.036 | 7.3e-09 |
| water64_g3x3__NPT_F__triclinic__shake_1.0E-10 | 1 | right | 0.036 | 7.3e-09 | right | 0.036 | 7.3e-09 | right | 0.036 | 7.3e-09 |
| water64_g3x3__NPT_F__triclinic__shake_1.0E-10 | 2 | right | 0.036 | 7.3e-09 | right | 0.036 | 7.3e-09 | right | 0.036 | 7.3e-09 |
| water64_g3x3__NPT_I__orthorhombic__shake_default | 1 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 |
| water64_g3x3__NPT_I__orthorhombic__shake_default | 2 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 |
| water64_g3x3__NPT_I__orthorhombic__shake_1.0E-10 | 1 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 |
| water64_g3x3__NPT_I__orthorhombic__shake_1.0E-10 | 2 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 |
| water64_g3x3__NPT_I__triclinic__shake_default | 1 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 |
| water64_g3x3__NPT_I__triclinic__shake_default | 2 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 |
| water64_g3x3__NPT_I__triclinic__shake_1.0E-10 | 1 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 |
| water64_g3x3__NPT_I__triclinic__shake_1.0E-10 | 2 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 |
| water64_g3x3__NPT_IA__orthorhombic__shake_default | 1 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 |
| water64_g3x3__NPT_IA__orthorhombic__shake_default | 2 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 |
| water64_g3x3__NPT_IA__orthorhombic__shake_1.0E-10 | 1 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 |
| water64_g3x3__NPT_IA__orthorhombic__shake_1.0E-10 | 2 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 | right | 0.058 | 7.3e-09 |
| water64_g3x3__NPT_IA__triclinic__shake_default | 1 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 |
| water64_g3x3__NPT_IA__triclinic__shake_default | 2 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 |
| water64_g3x3__NPT_IA__triclinic__shake_1.0E-10 | 1 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 |
| water64_g3x3__NPT_IA__triclinic__shake_1.0E-10 | 2 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 | right | 0.063 | 7.3e-09 |
| water64_g3x3__MSST__orthorhombic__shake_default | 1 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.044 | 7.3e-09 |
| water64_g3x3__MSST__orthorhombic__shake_default | 2 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.044 | 7.3e-09 |
| water64_g3x3__MSST__orthorhombic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.044 | 7.3e-09 |
| water64_g3x3__MSST__orthorhombic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.044 | 7.3e-09 |
| water64_g3x3__MSST_DAMPED__orthorhombic__shake_default | 1 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.043 | 7.3e-09 |
| water64_g3x3__MSST_DAMPED__orthorhombic__shake_default | 2 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.043 | 7.3e-09 |
| water64_g3x3__MSST_DAMPED__orthorhombic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.043 | 7.3e-09 |
| water64_g3x3__MSST_DAMPED__orthorhombic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.043 | 7.3e-09 |
| ammonia64_g4x6__NPE_F__orthorhombic__shake_default | 1 | hangs (in MD step 1) |  |  | right | 0.025 | 7.4e-09 | right | 0.025 | 7.4e-09 |
| ammonia64_g4x6__NPE_F__orthorhombic__shake_default | 2 | hangs (in MD step 1) |  |  | right | 0.025 | 7.4e-09 | right | 0.025 | 7.4e-09 |
| ammonia64_g4x6__NPE_F__orthorhombic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | right | 0.025 | 7.4e-09 | right | 0.025 | 7.4e-09 |
| ammonia64_g4x6__NPE_F__orthorhombic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | right | 0.025 | 7.4e-09 | right | 0.025 | 7.4e-09 |
| ammonia64_g4x6__NPE_F__triclinic__shake_default | 1 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.027 | 7.4e-09 | right | 0.027 | 7.4e-09 |
| ammonia64_g4x6__NPE_F__triclinic__shake_default | 2 | hangs (in MD step 1) |  |  | right | 0.027 | 7.4e-09 | right | 0.027 | 7.4e-09 |
| ammonia64_g4x6__NPE_F__triclinic__shake_1.0E-10 | 1 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.027 | 7.4e-09 | right | 0.027 | 7.4e-09 |
| ammonia64_g4x6__NPE_F__triclinic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | right | 0.027 | 7.4e-09 | right | 0.027 | 7.4e-09 |
| ammonia64_g4x6__NPE_I__orthorhombic__shake_default | 1 | hangs (in MD step 1) |  |  | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPE_I__orthorhombic__shake_default | 2 | hangs (in MD step 1) |  |  | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPE_I__orthorhombic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPE_I__orthorhombic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPE_I__triclinic__shake_default | 1 | hangs (in MD step 1) |  |  | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPE_I__triclinic__shake_default | 2 | hangs (in MD step 1) |  |  | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPE_I__triclinic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPE_I__triclinic__shake_1.0E-10 | 2 | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPT_F__orthorhombic__shake_default | 1 | right | 0.027 | 7.4e-09 | right | 0.027 | 7.4e-09 | right | 0.027 | 7.4e-09 |
| ammonia64_g4x6__NPT_F__orthorhombic__shake_default | 2 | right | 0.027 | 7.4e-09 | right | 0.027 | 7.4e-09 | right | 0.027 | 7.4e-09 |
| ammonia64_g4x6__NPT_F__orthorhombic__shake_1.0E-10 | 1 | right | 0.027 | 7.4e-09 | right | 0.027 | 7.4e-09 | right | 0.027 | 7.4e-09 |
| ammonia64_g4x6__NPT_F__orthorhombic__shake_1.0E-10 | 2 | right | 0.027 | 7.4e-09 | right | 0.027 | 7.4e-09 | right | 0.027 | 7.4e-09 |
| ammonia64_g4x6__NPT_F__triclinic__shake_default | 1 | right | 0.031 | 7.4e-09 | right | 0.031 | 7.4e-09 | right | 0.031 | 7.4e-09 |
| ammonia64_g4x6__NPT_F__triclinic__shake_default | 2 | right | 0.031 | 7.4e-09 | right | 0.031 | 7.4e-09 | right | 0.031 | 7.4e-09 |
| ammonia64_g4x6__NPT_F__triclinic__shake_1.0E-10 | 1 | right | 0.031 | 7.4e-09 | right | 0.031 | 7.4e-09 | right | 0.031 | 7.4e-09 |
| ammonia64_g4x6__NPT_F__triclinic__shake_1.0E-10 | 2 | right | 0.031 | 7.4e-09 | right | 0.031 | 7.4e-09 | right | 0.031 | 7.4e-09 |
| ammonia64_g4x6__NPT_I__orthorhombic__shake_default | 1 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPT_I__orthorhombic__shake_default | 2 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPT_I__orthorhombic__shake_1.0E-10 | 1 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPT_I__orthorhombic__shake_1.0E-10 | 2 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPT_I__triclinic__shake_default | 1 | right | 0.024 | 7.4e-09 | right | 0.024 | 7.4e-09 | right | 0.024 | 7.4e-09 |
| ammonia64_g4x6__NPT_I__triclinic__shake_default | 2 | right | 0.024 | 7.4e-09 | right | 0.024 | 7.4e-09 | right | 0.024 | 7.4e-09 |
| ammonia64_g4x6__NPT_I__triclinic__shake_1.0E-10 | 1 | right | 0.023 | 7.4e-09 | right | 0.023 | 7.4e-09 | right | 0.023 | 7.4e-09 |
| ammonia64_g4x6__NPT_I__triclinic__shake_1.0E-10 | 2 | right | 0.023 | 7.4e-09 | right | 0.023 | 7.4e-09 | right | 0.023 | 7.4e-09 |
| ammonia64_g4x6__NPT_IA__orthorhombic__shake_default | 1 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPT_IA__orthorhombic__shake_default | 2 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPT_IA__orthorhombic__shake_1.0E-10 | 1 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPT_IA__orthorhombic__shake_1.0E-10 | 2 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 | right | 0.013 | 7.4e-09 |
| ammonia64_g4x6__NPT_IA__triclinic__shake_default | 1 | right | 0.024 | 7.4e-09 | right | 0.024 | 7.4e-09 | right | 0.024 | 7.4e-09 |
| ammonia64_g4x6__NPT_IA__triclinic__shake_default | 2 | right | 0.024 | 7.4e-09 | right | 0.024 | 7.4e-09 | right | 0.024 | 7.4e-09 |
| ammonia64_g4x6__NPT_IA__triclinic__shake_1.0E-10 | 1 | right | 0.023 | 7.4e-09 | right | 0.023 | 7.4e-09 | right | 0.023 | 7.4e-09 |
| ammonia64_g4x6__NPT_IA__triclinic__shake_1.0E-10 | 2 | right | 0.023 | 7.4e-09 | right | 0.023 | 7.4e-09 | right | 0.023 | 7.4e-09 |
| ammonia64_g4x6__MSST__orthorhombic__shake_default | 1 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.016 | 7.4e-09 |
| ammonia64_g4x6__MSST__orthorhombic__shake_default | 2 | aborts (Error in inversion common/linear_systems.F:51) |  |  | hangs (in MD step 1) |  |  | right | 0.016 | 7.4e-09 |
| ammonia64_g4x6__MSST__orthorhombic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | hangs (in MD step 1) |  |  | right | 0.016 | 7.4e-09 |
| ammonia64_g4x6__MSST__orthorhombic__shake_1.0E-10 | 2 | aborts (Error in inversion common/linear_systems.F:51) |  |  | hangs (in MD step 1) |  |  | right | 0.016 | 7.4e-09 |
| ammonia64_g4x6__MSST_DAMPED__orthorhombic__shake_default | 1 | hangs (in MD step 1) |  |  | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.014 | 7.4e-09 |
| ammonia64_g4x6__MSST_DAMPED__orthorhombic__shake_default | 2 | hangs (in MD step 1) |  |  | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.014 | 7.4e-09 |
| ammonia64_g4x6__MSST_DAMPED__orthorhombic__shake_1.0E-10 | 1 | hangs (in MD step 1) |  |  | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.014 | 7.4e-09 |
| ammonia64_g4x6__MSST_DAMPED__orthorhombic__shake_1.0E-10 | 2 | hangs (in MD step 1) |  |  | aborts (Error in inversion common/linear_systems.F:51) |  |  | right | 0.014 | 7.4e-09 |
| nitrogen32_collective__NPE_F__orthorhombic__shake_default | 1 | aborts (An invalid set of cell vectors was specified. The cell volume is too small cell_methods.F:208) |  |  | right | 0.044 | 5.1e-07 | right | 0.044 | 5.1e-07 |
| nitrogen32_collective__NPE_F__orthorhombic__shake_default | 2 | aborts (MPI error 15 in mpi_allreduce @ mp_sum_dm : MPI_ERR_TRUNCATE: message truncated mpiwrap/message_passing.F:1459) |  |  | right | 0.044 | 5.1e-07 | right | 0.044 | 5.1e-07 |
| nitrogen32_collective__NPE_F__orthorhombic__shake_1.0E-10 | 1 | aborts (An invalid set of cell vectors was specified. The cell volume is too small cell_methods.F:208) |  |  | right | 0.044 | 4.9e-09 | right | 0.044 | 4.9e-09 |
| nitrogen32_collective__NPE_F__orthorhombic__shake_1.0E-10 | 2 | aborts (MPI error 15 in mpi_allreduce @ mp_sum_dm : MPI_ERR_TRUNCATE: message truncated mpiwrap/message_passing.F:1459) |  |  | right | 0.044 | 4.9e-09 | right | 0.044 | 4.9e-09 |
| nitrogen32_collective__NPE_F__triclinic__shake_default | 1 | aborts (An invalid set of cell vectors was specified. The cell volume is too small cell_methods.F:208) |  |  | right | 0.046 | 5.3e-07 | right | 0.046 | 5.3e-07 |
| nitrogen32_collective__NPE_F__triclinic__shake_default | 2 | aborts (MPI error 15 in mpi_allreduce @ mp_sum_dm : MPI_ERR_TRUNCATE: message truncated mpiwrap/message_passing.F:1459) |  |  | right | 0.046 | 5.2e-07 | right | 0.046 | 5.2e-07 |
| nitrogen32_collective__NPE_F__triclinic__shake_1.0E-10 | 1 | aborts (An invalid set of cell vectors was specified. The cell volume is too small cell_methods.F:208) |  |  | right | 0.045 | 4.9e-09 | right | 0.045 | 4.9e-09 |
| nitrogen32_collective__NPE_F__triclinic__shake_1.0E-10 | 2 | aborts (MPI error 15 in mpi_allreduce @ mp_sum_dm : MPI_ERR_TRUNCATE: message truncated mpiwrap/message_passing.F:1459) |  |  | right | 0.045 | 4.9e-09 | right | 0.045 | 4.9e-09 |
| nitrogen32_collective__NPE_I__orthorhombic__shake_default | 1 | aborts (An invalid set of cell vectors was specified. The cell volume is too small cell_methods.F:208) |  |  | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 |
| nitrogen32_collective__NPE_I__orthorhombic__shake_default | 2 | aborts (An invalid set of cell vectors was specified. The cell volume is too small cell_methods.F:208) |  |  | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 |
| nitrogen32_collective__NPE_I__orthorhombic__shake_1.0E-10 | 1 | aborts (An invalid set of cell vectors was specified. The cell volume is too small cell_methods.F:208) |  |  | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 |
| nitrogen32_collective__NPE_I__orthorhombic__shake_1.0E-10 | 2 | aborts (An invalid set of cell vectors was specified. The cell volume is too small cell_methods.F:208) |  |  | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 |
| nitrogen32_collective__NPE_I__triclinic__shake_default | 1 | aborts (An invalid set of cell vectors was specified. The cell volume is too small cell_methods.F:208) |  |  | right | 0.011 | 5.2e-07 | right | 0.011 | 5.2e-07 |
| nitrogen32_collective__NPE_I__triclinic__shake_default | 2 | aborts (An invalid set of cell vectors was specified. The cell volume is too small cell_methods.F:208) |  |  | right | 0.011 | 5.2e-07 | right | 0.011 | 5.2e-07 |
| nitrogen32_collective__NPE_I__triclinic__shake_1.0E-10 | 1 | aborts (An invalid set of cell vectors was specified. The cell volume is too small cell_methods.F:208) |  |  | right | 0.011 | 4.9e-09 | right | 0.011 | 4.9e-09 |
| nitrogen32_collective__NPE_I__triclinic__shake_1.0E-10 | 2 | aborts (An invalid set of cell vectors was specified. The cell volume is too small cell_methods.F:208) |  |  | right | 0.011 | 4.9e-09 | right | 0.011 | 4.9e-09 |
| nitrogen32_collective__NPT_F__orthorhombic__shake_default | 1 | right | 0.053 | 5.1e-07 | right | 0.053 | 5.1e-07 | right | 0.053 | 5.1e-07 |
| nitrogen32_collective__NPT_F__orthorhombic__shake_default | 2 | right | 0.053 | 5.0e-07 | right | 0.053 | 5.0e-07 | right | 0.053 | 5.0e-07 |
| nitrogen32_collective__NPT_F__orthorhombic__shake_1.0E-10 | 1 | right | 0.053 | 4.9e-09 | right | 0.053 | 4.9e-09 | right | 0.053 | 4.9e-09 |
| nitrogen32_collective__NPT_F__orthorhombic__shake_1.0E-10 | 2 | right | 0.053 | 4.9e-09 | right | 0.053 | 4.9e-09 | right | 0.053 | 4.9e-09 |
| nitrogen32_collective__NPT_F__triclinic__shake_default | 1 | right | 0.055 | 5.3e-07 | right | 0.055 | 5.3e-07 | right | 0.055 | 5.3e-07 |
| nitrogen32_collective__NPT_F__triclinic__shake_default | 2 | right | 0.055 | 5.1e-07 | right | 0.055 | 5.1e-07 | right | 0.055 | 5.1e-07 |
| nitrogen32_collective__NPT_F__triclinic__shake_1.0E-10 | 1 | right | 0.054 | 4.9e-09 | right | 0.054 | 4.9e-09 | right | 0.054 | 4.9e-09 |
| nitrogen32_collective__NPT_F__triclinic__shake_1.0E-10 | 2 | right | 0.054 | 4.9e-09 | right | 0.054 | 4.9e-09 | right | 0.054 | 4.9e-09 |
| nitrogen32_collective__NPT_I__orthorhombic__shake_default | 1 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 |
| nitrogen32_collective__NPT_I__orthorhombic__shake_default | 2 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 |
| nitrogen32_collective__NPT_I__orthorhombic__shake_1.0E-10 | 1 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 |
| nitrogen32_collective__NPT_I__orthorhombic__shake_1.0E-10 | 2 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 |
| nitrogen32_collective__NPT_I__triclinic__shake_default | 1 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 |
| nitrogen32_collective__NPT_I__triclinic__shake_default | 2 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 |
| nitrogen32_collective__NPT_I__triclinic__shake_1.0E-10 | 1 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 |
| nitrogen32_collective__NPT_I__triclinic__shake_1.0E-10 | 2 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 |
| nitrogen32_collective__NPT_IA__orthorhombic__shake_default | 1 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 |
| nitrogen32_collective__NPT_IA__orthorhombic__shake_default | 2 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 |
| nitrogen32_collective__NPT_IA__orthorhombic__shake_1.0E-10 | 1 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 |
| nitrogen32_collective__NPT_IA__orthorhombic__shake_1.0E-10 | 2 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 |
| nitrogen32_collective__NPT_IA__triclinic__shake_default | 1 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 |
| nitrogen32_collective__NPT_IA__triclinic__shake_default | 2 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 | right | 0.010 | 5.3e-07 |
| nitrogen32_collective__NPT_IA__triclinic__shake_1.0E-10 | 1 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 |
| nitrogen32_collective__NPT_IA__triclinic__shake_1.0E-10 | 2 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 | right | 0.010 | 4.9e-09 |
| nitrogen32_collective__MSST__orthorhombic__shake_default | 1 | wrong (energies are NaN, constraints) | nan | nan | wrong (energies are NaN, constraints) | nan | nan | right | 0.000 | 5.2e-07 |
| nitrogen32_collective__MSST__orthorhombic__shake_default | 2 | aborts (MPI error 15 in mpi_allreduce @ mp_sum_dm : MPI_ERR_TRUNCATE: message truncated mpiwrap/message_passing.F:1459) |  |  | wrong (energies are NaN, constraints) | nan | nan | right | 0.000 | 5.2e-07 |
| nitrogen32_collective__MSST__orthorhombic__shake_1.0E-10 | 1 | wrong (energies are NaN, constraints) | nan | nan | wrong (energies are NaN, constraints) | nan | nan | right | 0.000 | 5.0e-09 |
| nitrogen32_collective__MSST__orthorhombic__shake_1.0E-10 | 2 | aborts (MPI error 15 in mpi_allreduce @ mp_sum_dm : MPI_ERR_TRUNCATE: message truncated mpiwrap/message_passing.F:1459) |  |  | wrong (energies are NaN, constraints) | nan | nan | right | 0.000 | 5.0e-09 |
| nitrogen32_collective__MSST_DAMPED__orthorhombic__shake_default | 1 | wrong (energies are NaN, constraints) | nan | nan | wrong (energies are NaN, constraints) | nan | nan | right | 0.000 | 5.3e-07 |
| nitrogen32_collective__MSST_DAMPED__orthorhombic__shake_default | 2 | aborts (MPI error 15 in mpi_allreduce @ mp_sum_dm : MPI_ERR_TRUNCATE: message truncated mpiwrap/message_passing.F:1459) |  |  | wrong (energies are NaN, constraints) | nan | nan | right | 0.000 | 5.3e-07 |
| nitrogen32_collective__MSST_DAMPED__orthorhombic__shake_1.0E-10 | 1 | wrong (energies are NaN, constraints) | nan | nan | wrong (energies are NaN, constraints) | nan | nan | right | 0.000 | 5.0e-09 |
| nitrogen32_collective__MSST_DAMPED__orthorhombic__shake_1.0E-10 | 2 | aborts (MPI error 15 in mpi_allreduce @ mp_sum_dm : MPI_ERR_TRUNCATE: message truncated mpiwrap/message_passing.F:1459) |  |  | wrong (energies are NaN, constraints) | nan | nan | right | 0.000 | 5.0e-09 |
| water32_flexible__NPE_F__orthorhombic | 1 | right | 0.093 |  | right | 0.093 |  | right | 0.093 |  |
| water32_flexible__NPE_F__orthorhombic | 2 | right | 0.093 |  | right | 0.093 |  | right | 0.093 |  |
| water32_flexible__NPE_F__triclinic | 1 | right | 0.093 |  | right | 0.093 |  | right | 0.093 |  |
| water32_flexible__NPE_F__triclinic | 2 | right | 0.093 |  | right | 0.093 |  | right | 0.093 |  |
| water32_flexible__NPE_I__orthorhombic | 1 | right | 0.083 |  | right | 0.083 |  | right | 0.083 |  |
| water32_flexible__NPE_I__orthorhombic | 2 | right | 0.083 |  | right | 0.083 |  | right | 0.083 |  |
| water32_flexible__NPE_I__triclinic | 1 | right | 0.082 |  | right | 0.082 |  | right | 0.082 |  |
| water32_flexible__NPE_I__triclinic | 2 | right | 0.082 |  | right | 0.082 |  | right | 0.082 |  |
| water32_flexible__NPT_F__orthorhombic | 1 | right | 0.080 |  | right | 0.080 |  | right | 0.080 |  |
| water32_flexible__NPT_F__orthorhombic | 2 | right | 0.080 |  | right | 0.080 |  | right | 0.080 |  |
| water32_flexible__NPT_F__triclinic | 1 | right | 0.079 |  | right | 0.079 |  | right | 0.079 |  |
| water32_flexible__NPT_F__triclinic | 2 | right | 0.079 |  | right | 0.079 |  | right | 0.079 |  |
| water32_flexible__NPT_I__orthorhombic | 1 | right | 0.074 |  | right | 0.074 |  | right | 0.074 |  |
| water32_flexible__NPT_I__orthorhombic | 2 | right | 0.074 |  | right | 0.074 |  | right | 0.074 |  |
| water32_flexible__NPT_I__triclinic | 1 | right | 0.075 |  | right | 0.075 |  | right | 0.075 |  |
| water32_flexible__NPT_I__triclinic | 2 | right | 0.075 |  | right | 0.075 |  | right | 0.075 |  |
| water32_flexible__NPT_IA__orthorhombic | 1 | right | 0.074 |  | right | 0.074 |  | right | 0.074 |  |
| water32_flexible__NPT_IA__orthorhombic | 2 | right | 0.074 |  | right | 0.074 |  | right | 0.074 |  |
| water32_flexible__NPT_IA__triclinic | 1 | right | 0.075 |  | right | 0.075 |  | right | 0.075 |  |
| water32_flexible__NPT_IA__triclinic | 2 | right | 0.075 |  | right | 0.075 |  | right | 0.075 |  |
| water32_flexible__MSST__orthorhombic | 1 | right | 0.085 |  | right | 0.085 |  | right | 0.085 |  |
| water32_flexible__MSST__orthorhombic | 2 | right | 0.085 |  | right | 0.085 |  | right | 0.085 |  |
| water32_flexible__MSST_DAMPED__orthorhombic | 1 | right | 0.085 |  | right | 0.085 |  | right | 0.085 |  |
| water32_flexible__MSST_DAMPED__orthorhombic | 2 | right | 0.085 |  | right | 0.085 |  | right | 0.085 |  |
