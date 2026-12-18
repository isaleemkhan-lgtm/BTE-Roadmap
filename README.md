# Oxygen diffusion in a tissue-engineered scaffold

A Python model of how oxygen spreads through a scaffold in one dimension.
The aim is to find how thick a scaffold can be before the cells at its core
run out of oxygen. This project is in progress.

## The model

Oxygen concentration C(x, t) follows Fick's second law:

    dC/dt = D * d²C/dx²

where D is the diffusion coefficient. I solve it with an explicit
finite-difference scheme: each grid point is updated from itself and its
two neighbours,

    C[i] += D * dt / dx² * (C[i+1] - 2*C[i] + C[i-1])

The scheme is only stable if D * dt / dx² <= 0.5.

## Status

Done:
- 1D solver for Fick's second law (NumPy) with fixed boundary values
- Stability test: with an unstable time step the solution blows up; with a
  stable one it behaves correctly (figure below)

![Stable vs unstable time step](figures/stability.png)

In progress / planned:
- Add oxygen consumption by cells, and validate against the exact
  analytical steady-state solution
- Find the critical scaffold thickness before the core becomes hypoxic
- Use published values for cell oxygen consumption and diffusion
- Link diffusion to scaffold porosity (PCL, collagen, hydrogel)
- Extend to include flow, as in a perfusion bioreactor

## Running it

    pip install numpy matplotlib
    python "Diffusion Project/Diffusion_project/project19.py"

## Author

Ismail Khan, medical student, Barts and The London.
The `learning/` folder holds earlier Python exercises.
