# GW and static COHSEX of slabs at the Γ point: GAPW and GPW

Inputs, outputs and scripts for a CP2K pull request after which *GW* and static COHSEX of slabs (periodic in x and y) at the Γ point use the same code for `METHOD GPW` and `METHOD GAPW`.

![Band gap of MoS2](figure.png)

- `MoS2/`: indirect band gap of monolayer MoS₂, 3×3 and 4×4 cell, Γ point only, aug-SZV-MOLOPT-GTH basis set and GTH-PBE pseudopotentials, static COHSEX and G₀W₀@PBE for `RI_AO_RATIO` 1.5, 2, 2.5, 3 and 4. `GAPW_master` and `GPW_master`: current CP2K master of 30 December 2026 (commit 62e18c267); `GAPW_pull_request` and `GPW_pull_request`: with the pull request. The bars in (c) and (f) are the mean wall time of the five values of `RI_AO_RATIO`. All runs used 8 MPI processes with 2 threads each, eight runs at the same time on one node with 128 cores.
- `results.csv`: all band gaps, wall times and the memory per process.
- `water_layer/`: a layer of water. `GAPW` and `GPW`: GTH pseudopotentials; `AE4`: all electrons with `EPSFIT` 1E-4. With the pull request, the G₀W₀@PBE gaps are 16.403 eV (GAPW), 16.404 eV (GPW) and 16.680 eV (all electrons). `master` also has `AE6`: all electrons with `EPSFIT` 1E-6.
- `08_RIRS_G0W0_PBE_2D_Gamma_H2_tilted_all_electron.inp`: the new regression test (its basis set is in `REGTEST_BASIS` of the same folder in CP2K).
- `figure.py`: draws the figure from `results.csv` (`python3 figure.py figure.png`).

User names, computer names and folder names were removed from the outputs.
