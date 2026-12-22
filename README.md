# CP2K: molecular dynamics with constraints and a barostat (NPE_F, NPE_I, MSST, MSST_DAMPED)

## What is wrong

Molecular dynamics with constraints (rigid water with `G3X3`, rigid ammonia with `G4X6`, a fixed bond length with `COLLECTIVE`) and a barostat works in CP2K only in the ensembles NPT_I, NPT_IA and NPT_F. In the other four ensembles with a barostat, NPE_F, NPE_I, MSST and MSST_DAMPED, the run hangs in the first MD step, stops with an error message or gives NaN energies.

Cause: when the cell changes during a step, SHAKE and RATTLE need the factors by which the barostat scales positions and velocities in that step, and RATTLE also needs the cell velocity. `shake_roll_control` and `rattle_roll_control` (`src/constraint.F`) build the 3x3 matrices of the scaling factors only if the ensemble is NPT_I, NPT_IA or NPT_F, and `rattle_roll_setup` (`src/motion/integrator_utils.F`) hands the cell velocity to RATTLE only in these three ensembles. In the other four ensembles the matrices are used without ever being set. A stack trace of a hanging NPE_F run ends in the SHAKE loop of one molecule in `shake_roll_control`, which never converges with such a matrix.

MSST and MSST_DAMPED have three more errors that only show up with constraints:

- the integrators pass 0 instead of 1 as position scaling factor of the y and z direction, which MSST does not scale (`src/motion/integrator.F`);
- with `CONSTRAINT_INIT T` the velocities are initialised twice, and each time the shock velocity is multiplied by the square root of the total mass (`src/motion/md_vel_utils.F`), so the barostat uses a shock velocity that is too large by this factor (about 1000 for 32 water molecules);
- only MSST_DAMPED: the integrator damps the cell velocity and then, at the start of the SHAKE iteration, puts the saved cell velocity back, so the first of the four damping steps of every MD step is lost, while the particles still get the energy of four damping steps (`src/motion/integrator.F`).

The errors are corrected in two pull requests that build on each other. The first sets the matrices in every ensemble and gives RATTLE the cell velocity in NPE_F and NPE_I. The second gives RATTLE the cell velocity in MSST and MSST_DAMPED and corrects the three errors above.

## Test set

The set was fixed before the runs (`make_inputs.py` writes all inputs, `inputs/cases.txt` lists them); no case was removed afterwards. It is every combination of

- ensemble: NPE_F, NPE_I, NPT_F, NPT_I, NPT_IA, MSST, MSST_DAMPED (all ensembles of CP2K with a barostat that have an integrator);
- system with constraints: 32 rigid SPC/E water molecules (`G3X3`), 64 rigid water molecules (`G3X3`), 64 rigid ammonia molecules (`G4X6`, force field of `tests/Fist/regtest-3/nh3_4x6_npt.inp`), 32 rigid N2 molecules in the alpha-N2 crystal (`COLLECTIVE` distance constraint);
- cell: orthorhombic and triclinic (the orthorhombic cell sheared; angles 86.6, 88.1 and 86.6 degrees). MSST and MSST_DAMPED only orthorhombic, because their integrator changes only the xx element of the cell matrix;
- `SHAKE_TOLERANCE`: default (1.0E-6) and 1.0E-10;
- 1 and 2 MPI ranks.

This gives 96 inputs and 192 runs with constraints. As a control, 32 flexible water molecules without constraints run in the same ensembles and cells (12 inputs, 24 runs).

Every run has 400 MD steps (2 fs with constraints, 0.25 fs for flexible water), the NPT ensembles use a CSVR thermostat, all start structures fulfil the constraints and `CONSTRAINT_INIT T` makes the start velocities fulfil them too, so that the conserved quantity is defined from step 0 on.

MSST parameters: `PRESSURE 2000` bar and `V_SHOCK 500` m/s. A first choice (1 bar, 2000 m/s) was replaced before the runs with the fixed code were made, because the cell then expands, and for a cell larger than the start cell CP2K leaves the shock term out of the barostat force but keeps it in the conserved quantity (`update_veps` in `src/motion/integrator_utils.F`: "Chooses only the compressive solution"). The conserved quantity is then not constant by construction and could not serve as the reference: in trial runs with the first choice it changed by 0.5 M v_s^2 (1 - V/V_0)^2 (M total mass, v_s shock velocity, V and V_0 current and start volume), up to 2 meV per atom. With the slow shock this term stays far below the limit used here.

## What counts as right

The reference is the conserved quantity of each ensemble, which the integrator must keep constant, and the constraint values. A run is

- **right** if it reaches step 400 within 60 s, the conserved quantity never deviates by more than 0.5 meV per atom from its value at step 0, and every constrained distance in every printed frame (every 20 steps) agrees with its constraint value within 1.0E-5 angstrom;
- **hangs** if it has not ended after 60 s (the runs that end need at most 12 s);
- **aborts** if CP2K stops with an error message;
- **wrong** if it ends but the energies are NaN or one of the limits is exceeded.

Both limits were fixed before the runs. The flexible-water controls show the size of the deviation of the conserved quantity without constraints: at most 0.093 meV per atom.

One criterion was made stricter after the first runs. At first the conserved quantity of MSST_DAMPED was not judged, on the assumption that the damping removes energy. That was wrong: the integrator gives the energy that the damping takes from the barostat to the particles, so the conserved quantity has to stay constant, as the flexible-water control shows. With a first version of the fix (without the third MSST point above) the MSST_DAMPED runs with constraints ended and fulfilled the constraints, but the conserved quantity deviated by 0.13 to 0.51 meV per atom, against 0.085 without constraints; this is how the lost damping step was found. All runs with the fix were then repeated with the final version, and MSST_DAMPED is judged like every other ensemble.

## Result

| runs | current CP2K master | first pull request | both pull requests |
|---|---|---|---|
| 96 with constraints in NPT_I, NPT_IA, NPT_F | 96 right | 96 right | 96 right |
| 64 with constraints in NPE_F, NPE_I | 0 right: 35 hang, 29 abort | 64 right | 64 right |
| 32 with constraints in MSST, MSST_DAMPED | 0 right: 22 hang, 6 abort, 4 give NaN | 0 right: 16 hang, 8 abort, 8 give NaN | 32 right |
| 24 without constraints (control) | 24 right | 24 right | 24 right |

The 35 aborts of the current CP2K master have three different messages: "Error in inversion" (15), "An invalid set of cell vectors was specified. The cell volume is too small" (12) and an MPI error in `mp_sum_dm` (8). Which of the failures appears depends on what the unset matrices happen to contain.

With both pull requests, the largest deviation of the conserved quantity in the 192 runs with constraints is 0.094 meV per atom and the largest deviation of a constrained distance is 5.3E-7 angstrom. The energies of the 120 runs that were right before (NPT ensembles and controls) are identical in all three versions; those of the 72 NPE_F and NPE_I runs are identical with the first and with both pull requests.

Example, 32 rigid water molecules, orthorhombic cell, 1 MPI rank, largest deviation of the conserved quantity in meV per atom:

| ensemble | flexible water (no constraints) | rigid water, the current CP2K master | rigid water, both pull requests |
|---|---|---|---|
| NPT_F | 0.08 | 0.07 | 0.07 |
| NPE_F | 0.09 | hangs in MD step 1 | 0.07 |
| NPE_I | 0.08 | hangs in MD step 1 | 0.05 |
| MSST | 0.08 | hangs in MD step 1 | 0.09 |
| MSST_DAMPED | 0.09 | hangs in MD step 1 | 0.06 |

All 216 runs with each of the three versions are in `table_all_cases.md`.

## Files

- `make_inputs.py`: writes `inputs/*.inp` and `inputs/cases.txt` from the start structures in `start_structures/` (32 water molecules of the CP2K regtests `tests/Fist/regtest-2/H2O-32_NPT.inp`, 64 ammonia molecules and `charmm.pot` of `tests/Fist/sample_pdb/NH3.pdb` and `tests/Fist/sample_pot/charmm.pot`; all molecules are made exactly rigid).
- `run_all.sh <cp2k.psmp> <label> <cores>`: runs every input on 1 and 2 MPI ranks with `timeout 60`, output in `outputs_<label>_np<ranks>/` (`.out`, `-1.ener`, `-pos-1.xyz`, `.exit` with exit code and run time; exit code 124 = stopped after 60 s).
- `all_outputs.tar.xz`: all output files of all runs, nothing left out (150 MB unpacked). Unpack it before `make_table.py` (`tar xJf all_outputs.tar.xz`).
- `neutral_paths.py`: account name and paths of the computer in the outputs were replaced by neutral words with this script.
- `make_table.py`: evaluates all runs and writes `table_all_cases.md`.

To rerun: `python3 make_inputs.py; ./run_all.sh <binary of the current CP2K master> current_master 4; ./run_all.sh <binary with the first pull request> first_pull_request 4; ./run_all.sh <binary with both> both_pull_requests 4; python3 make_table.py`.

## Versions

- `outputs_current_master_np1/`, `_np2/`: the current CP2K master, commit 45d27ec (22 Dec 2026);
- `outputs_first_pull_request_np1/`, `_np2/`: commit 5f630343fe (22 Dec 2026) plus the first pull request;
- `outputs_both_pull_requests_np1/`, `_np2/`: commit 28f6aee485 (22 Dec 2026) plus the changes of both pull requests. The files touched by the changes (`src/constraint.F`, `src/motion/integrator.F`, `src/motion/integrator_utils.F`, `src/motion/md_vel_utils.F`) are identical in these three commits;
- later `src/motion/md_vel_utils.F` was changed in the current CP2K master. All 216 runs were therefore repeated with commit 2f04891c6d (22 Dec 2026) plus both pull requests: all energies of all steps are identical to those in `outputs_both_pull_requests_np1/` and `_np2/`;
- GCC 14.3.0, Open MPI, OpenBLAS 0.3.30, release build (`cp2k.psmp`), one OpenMP thread, login node of the cluster Otus (PC2 Paderborn).
