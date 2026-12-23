# HLTH-20035: Lean 4 Mathematical Model Formalization for HLTH-20035: HLTH-20035: Formal Statistical & Ethical Theory of Community Engagement in Global Health Research (Lean 4)

[![Verify Lean 4](https://github.com/sntntHb/hlth-20035-community-engagement-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20035-community-engagement-lean4/actions/workflows/verify-lean4.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25468223.svg)](https://doi.org/10.5281/zenodo.25468223)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) resolution of the core statistical, methodological, and ethical resource-allocation questions in **HLTH-20035** (Paulina O. Tindana, Jerome A. Singh, C. Shawn Tracy, Ross E. G. Upshur, Abdallah S. Daar, Peter A. Singer, Janet Frohlich, and James V. Lavery, *"Grand Challenges in Global Health: Community Engagement in Research in Developing Countries"*, *PLOS Medicine* **4**(9), e273, 2007, `doi:10.1371/journal.pmed.0040273`).

## Main Formalized Theorems (`CommunityEngagementResolution.lean`)

| # | Lean 4 Theorem | Mathematical Statement & Global-Health Meaning |
|---|---|---|
| **1** | `engagement_variance_reduction` | Raising retention from $r_1$ to $r_2 > r_1$ via community engagement reduces estimator variance strictly by $
rac{\sigma^2(r_2 - r_1)}{n r_1 r_2} > 0$ and strictly lowers required enrollment multiplier $1/r$. |
| **2** | `nonresponse_bias_exact_formula` | Proves exact selection bias $\mu_1 - \mu = (1 - r)(\mu_1 - \mu_0)$ and strict bias shrinkage as participation $r$ increases. |
| **3** | `informed_consent_cascade_gain` | Proves two-stage valid-consent gain $(c_1 + \Delta)c_2 - c_1 c_2 = \Delta c_2 > 0$ and the exact condition under which community-level explanation dominates purely individual-level improvements. |
| **4** | `engagement_budget_sos_optimum` | Exact SOS optimality for trial failure risk $
rac{a^2}{x_C} + 
rac{b^2}{x_E}$ on $x_C + x_E = B > 0$, proving dedicated community engagement funding strictly dominates uniform/under-funded splits. |

## Verification
```bash
lean --version   # leanprover/lean4:v4.36.0
lean CommunityEngagementResolution.lean
python3 verify_all.py
```

## Citation

- **Version DOI (v1.0.0):** [10.5281/zenodo.25468223](https://doi.org/10.5281/zenodo.25468223)
- **Concept DOI (all versions):** [10.5281/zenodo.25468222](https://doi.org/10.5281/zenodo.25468222)
- **Zenodo Record:** https://zenodo.org/records/25468223

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
