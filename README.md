# GW and static COHSEX of slabs at the Γ point: GAPW and GPW

Inputs, outputs and scripts for a CP2K pull request that corrects the Γ-point correction of the screened Coulomb interaction *W* for slabs (periodic in x and y) with `METHOD GAPW`.

![Band gap of MoS2](figure.png)

- `MoS2/`: indirect band gap of monolayer MoS₂, 3×3 and 4×4 cell, Γ point only, aug-SZV-MOLOPT-GTH basis set and GTH-PBE pseudopotentials, static COHSEX and G₀W₀@PBE for `RI_AO_RATIO` 1.5, 2, 2.5, 3 and 4. `GAPW_master` and `GPW_master`: current CP2K master of 30 December 2026 (commit 62e18c267); `GAPW_pull_request`: with the pull request. All runs used 8 MPI processes with 2 threads each, eight runs at the same time on one node with 128 cores.
- `results.csv`: all band gaps, wall times and the memory per process.
- `water_layer/`: a layer of water. `GAPW` and `GPW`: GTH pseudopotentials; `AE4` and `AE6`: all electrons with `EPSFIT` 1E-4 and 1E-6. The G₀W₀@PBE gaps are 16.403 eV (GAPW) and 16.404 eV (GPW), and 16.680 and 16.681 eV (all electrons, both values of `EPSFIT`) with the pull request.
- `08_RIRS_G0W0_PBE_2D_Gamma_H2_tilted_GAPW.inp`: the new regression test.
- `figure.py`: draws the figure from `results.csv` (`python3 figure.py figure.png`).

User names, computer names and folder names were removed from the outputs.
