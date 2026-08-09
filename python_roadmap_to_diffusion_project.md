# Python Roadmap: Zero → Oxygen Diffusion Model (UCL Portfolio Project)

**Scope:** Tight — bare minimum needed to build the diffusion project, no detours.
**Pace:** 10+ hrs/week, ~4–4.5 weeks total.
**Approach:** Project-based, one new concept per step, each step reuses everything before it.

---

## Stage A — Absolute basics

- [ ] **1. Simple unit converter** (one input → one output)
      *New concept:* variables, `input()`, `print()`, arithmetic
- [ ] **2. Pass/fail checker** (single score vs. one pass mark)
      *New concept:* `if`/`else` — one branch only
- [ ] **3. Grade bander** (score → Fail/Pass/Merit/Distinction)
      *New concept:* `elif` chains, comparison operators

---

## Stage B — Repetition and reuse

- [ ] **4. Print pass/fail for a fixed list of scores**
      *New concept:* `for` loops over a list, no functions yet
- [ ] **5. Same as #4, but using `while` + a counter**
      *New concept:* `while` loops, manual indexing
- [ ] **6. Turn the grade-bander (#3) into a reusable function**
      *New concept:* `def`, parameters, `return`
- [ ] **7. Loop calling the function from #6 on real exam scores**
      *New concept:* combining loop + function
- [ ] **8. Manual mean/min/max/std of Paper B/C/D scores**
      *New concept:* accumulator pattern, basic maths module, nothing pre-built

---

## Stage C — Structured data

- [ ] **9. Store 3 years of results as a dictionary of lists**
      `{'B':[...], 'C':[...], 'D':[...]}`
      *New concept:* dictionaries, nested indexing
- [ ] **10. Loop through the dictionary printing a per-paper summary**
      *New concept:* iterating `.items()`, f-strings

---

## Stage D — NumPy

- [ ] **11. Convert #9's data into NumPy arrays, index/slice them**
      *New concept:* array creation, indexing, slicing — no maths yet
- [ ] **12. Recompute #8's stats using `np.mean`, `np.std`, elementwise z-scores**
      *New concept:* vectorised operations, broadcasting

---

## Stage E — Plotting

- [ ] **13. Single line plot of one paper's score across 3 years**
      *New concept:* `plt.plot`, axis labels, title, `savefig`
- [ ] **14. All three papers on one figure + cohort mean as a second line**
      *New concept:* multiple series, legends, styling

---

## Stage F — The core PDE concept (conceptual peak of the roadmap)

- [ ] **15. Represent a 1D rod as an array of grid points** (spatial setup only, no evolution)
      *New concept:* discretisation — continuous space → array
- [ ] **16. Simple neighbour-averaging "smoothing" pass on a 1D array** (toy rule, not real physics yet)
      *New concept:* update-from-neighbours pattern (the shape of a finite-difference step)
- [ ] **17. Same as #16, looped over time steps, fixed boundary values held constant**
      *New concept:* time-stepping loop + boundary conditions
- [ ] **18. Replace the toy smoothing rule with the real explicit finite-difference form of Fick's 2nd law**
      *New concept:* the actual governing equation
- [ ] **19. (Optional but valuable) Pick an unstable Δt, watch it blow up, then fix it**
      *New concept:* CFL/stability condition — doesn't gate anything downstream, skip if time-pressed

---

## Stage G — Assembling the final project

- [ ] **20. Store snapshots of the concentration array at intervals, plot them overlaid**
      *New concept:* data collection during a loop + reuse of Stage E plotting
- [ ] **21. Refactor the solver (#18/#19) into a function taking `D`, `thickness`, `dt` as parameters**
      *New concept:* function design for reusability
- [ ] **22. Loop the function over 3–4 scaffold thicknesses, plot penetration depth comparison**
      *New concept:* parameter sweep — the "bonus" biological insight (thick scaffolds → oxygen-starved core)
- [ ] **23. FINAL PROJECT — Oxygen diffusion through a tissue-engineered scaffold**
      Polished, documented, GitHub-ready. *New concept:* assembly + README + biological framing — the actual deliverable

---

## Notes

- Nothing in this list introduces more than one new idea at a time. The steepest single step is #18, softened by #16–17 doing the mechanical groundwork first.
- #19 is genuinely optional — include it if time allows; it builds real intuition for *why* Δt/Δx matter but isn't required for #20 onward.
- Stage C (dictionaries) is a genuinely new addition versus the original 8-project outline — a natural stepping stone between flat lists and NumPy arrays.
- **GitHub structure decision (still open):** either (A) one `learning-python` repo for #1–22 plus a separate clean repo for #23 alone, or (B) one repo with folders `01-...` through `23-...` showing visible progression. Leaning toward (A) for a cleaner flagship repo, but not yet decided.
