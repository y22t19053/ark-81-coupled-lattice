# ark-81-coupled-lattice

> **[After Tomorrow · 明日之后](2027/)**　[Watch the 60-second 2027 forecast](https://y22t19053.github.io/ark-81-coupled-lattice/2027/bulletin/) · [18 calls and sources](https://y22t19053.github.io/ark-81-coupled-lattice/2027/en/) · [中文专刊](https://y22t19053.github.io/ark-81-coupled-lattice/2027/cn/)

**A Zero-Dependency 81-Scenario Cybernetic Audit of Orbital AI Compute Dominance (2027 Q1 – 2036 Q4): Open-Loop Extrapolation vs. Uncollapsed Center-5 Negative-Feedback Coupling**

*Author: Jason Yao (Independent Researcher)*  
*License: MIT · Runtime: Python 3.10+ (100% Standard Library) + Vanilla HTML/SVG/JS Interactive Sandbox*

## 1. Motivation & Scope

On December 15, 2026, ARK Invest Chief Futurist Brett Winton (`@wintonARK`) published *Superintelligence & The Singularity*, modeling the 40-quarter frontier AI race (2027 Q1 through 2036 Q4) across $3^4 = 81$ discrete exogenous parameter combinations. In ARK's baseline simulation:

1. SpaceX scales from **13.0 GW** at year-end 2027 to **4,264 GW** by 2036 (86%–90% of global AI compute), leveraging a **3.6x** performance multiplier per cumulative training compute doubling.
2. Between 2028 and 2030, SpaceX leases **19%–35%** of its orbital compute capacity to compute-constrained terrestrial rivals (OpenAI, Anthropic, Google) at **3.5x–4.6x** scarcity rent multiples, recycling rival cashflows into reusable Starship orbital deployment before clawing external leasing back to **4%** by 2034.
3. Global enterprise AI software revenue reaches **$68.8 trillion/year** in 2036, with SpaceX overtaking frontier leaders most frequently in **2033 or 2034**, winning **80 of 81 scenarios** (98.8%), and capturing roughly **$42 trillion/year** (~61% market share).

This repository provides a clean-room, zero-dependency Python 3.10+ replication of that **80/81 open-loop baseline (`Mode A: ARK_Uncoupled`)** and tests its structural stability when embedded inside a closed-loop **9-node negative-feedback lattice (`Mode B: Center5_Coupled_Lattice`)** enforcing macroeconomic value-added conservation, endogenous lessee algorithmic sparsity, and low-Earth-orbit (LEO) vacuum radiative thermodynamics.

![Mode A: ARK Uncoupled 80/81 Baseline](./mode_a_ark_80of81.png)

![Mode B: Center-5 Coupled Lattice Collapse](./mode_b_coupled_collapse.png)

## 2. Topological Origin: Flying-Palace "Uncollapsed Center-5" Discrete Cybernetics

The coupled graph architecture draws its formal state-space topology from a classical discrete systems distinction in historical Chinese combinatorial modeling, specifically the **Flying-Palace Qimen (*Feipan*) "Uncollapsed Center-5" (*zhongwu bu ji kun*)** nine-node lattice:

* **Collapsed Center-5 (Open-Loop Reduction / Mode A):** In simplified eight-peripheral reductions (*zhuanpan ji kun*), the central ninth node (Palace 5, representing the host carrying vessel) is collapsed into a peripheral terrestrial node (Palace 2). Mathematically, eliminating the central conservation node removes the global macroeconomic budget constraint and decouples peripheral price/heat stress from countervailing feedback. Downstream AI software spending can then extrapolate monotonically to $68.8 trillion—or over $160 trillion in the $12\times$ wage-cap corner—without checking whether the host global economy possesses sufficient net value-added to pay the bill.
* **Uncollapsed Center-5 (Closed-Loop 9-Node Lattice / Mode B):** In the Flying-Palace formulation, **Palace 5 (`Center-5 Host Vessel`)** remains an explicit, non-collapsible ninth state variable anchored at the center of the directed graph, imposing strict energy, mass, and macroeconomic cashflow conservation across all eight surrounding nodes:

| Palace Node | Classical Designation | State-Machine Variable & Cybernetic Function |
| :-- | :-- | :-- |
| **Palace 5** | **Center-5 (Anchored Host Earth)** | **Host Macroeconomic GDP Vessel ($Y_t$)** — enforces soft carrying-capacity clamp on net enterprise AI software extraction |
| **Palace 1** | Kan-1 (Cashflow Water) | **Orbital Lease Cashflow Flywheel ($F_{\text{lease}}$)** — recycles third-party scarcity rent into Starship orbital capex |
| **Palace 2** | Kun-2 (Terrestrial Base) | **Terrestrial Triad Grid Compute ($K_{\text{terr}}$)** — aggregate grid-connected GW of OpenAI, Anthropic, and Google |
| **Palace 3** | Zhen-3 (Launch Impulse) | **Starship Orbital Deployment Cadence ($L_{\text{cadence}}$)** — quarterly gross mass-to-LEO industrial ramp |
| **Palace 4** | Xun-4 (Diffusion Wind) | **Model Distillation & Spillover ($\sigma_{\text{moat}}$)** — rate at which frontier capability diffuses to trailing labs |
| **Palace 6** | Qian-6 (Orbital Heaven) | **SpaceX Gross Orbital Compute ($K_{\text{spx}}$)** — installed SpaceX orbital + terrestrial AI capacity |
| **Palace 7** | Dui-7 (*Ding Breaks Geng*) | **Lessee Sparsity & RSI Escape ($E_{\text{RSI}}$)** — endogenous sparse MoE routing and lease defection triggered above $1.8\times$ rent |
| **Palace 8** | Gen-8 (Switching Friction) | **Enterprise Contract Retention ($1 - \chi$)** — workflow lock-in governing stock-flow revenue reallocation |
| **Palace 9** | Li-9 (*Fire Enters Tomb*) | **Vacuum Stefan-Boltzmann & SEU Tomb ($\Phi_{\text{tomb}}$)** — double-sided radiator mass drag and unserviceable LEO radiation attrition |

## 3. Mathematical Formalization

### 3.1 Exogenous $3^4 = 81$ Grid (40 Quarters: $t \in \{0, \dots, 39\}$)

The simulation evaluates the Cartesian product of four three-state exogenous parameters from `2027Q1` ($t = 0$) to `2036Q4` ($t = 39$):

1. `wage_cap_multiple` $W \in \{1.0, 4.0, 12.0\}$: asymptotic enterprise AI software spend ceiling relative to the global cognitive wage base.
2. `spillover_factor` $\sigma_{\text{moat}} \in \{0.78, 1.00, 1.15\}$: compute-to-capability moat retention exponent ($1.15$ = superlinear proprietary moat; $0.78$ = rapid distillation spillover).
3. `annual_churn_rate` $\chi \in \{0.10, 0.20, 0.35\}$: annual enterprise customer switching rate, yielding quarterly reallocation rate $\chi_q = 1 - (1 - \chi)^{1/4}$.
4. `terrestrial_cagr` $g_{\text{terr}} \in \{0.18, 0.28, 0.44\}$: compound annual grid-compute growth rate of the terrestrial frontier triad (OpenAI, Anthropic, Google).

Both modes share identical structural equations parameterized by three continuous damping knobs $(\alpha, \beta, \gamma) \in [0, 1.2]^3$, where **Mode A** is the uncoupled limit $(0, 0, 0)$ and **Mode B** is the unit-coupled lattice $(1, 1, 1)$.

### 3.2 Three Coupled Physical & Economic Operators

#### Operator 1 ($\alpha$): Center-5 Host Vessel Clamp (Macroeconomic Value-Added Conservation)

In an uncoupled logistic TAM curve $R_{\text{unc}}(t)$, setting $W = 4.0$ yields $R_{\text{unc}}(2036\text{Q4}) = \$68.80\text{T}$, while $W = 12.0$ exceeds $\$185\text{T}$—implying that enterprise software vendors extract 39% to >100% of projected 2036 world GDP ($Y_{2036} \approx \$174\text{T}$ from a $\$122\text{T}$ 2027 base growing at $3.6\%/\text{yr}$). Under Operator 1, sustainable net enterprise AI software expenditure is bounded by a smooth Cesaro/Michaelis-Menten carrying capacity $C_{\text{host}}(t) = 0.088 \, Y(t)$ ($\approx \$15.3\text{T}$ ceiling in 2036):

$$R_{\text{ind}}(t) = (1 - \alpha) R_{\text{unc}}(t) + \alpha \frac{R_{\text{unc}}(t) \cdot C_{\text{host}}(t)}{\sqrt{R_{\text{unc}}(t)^2 + C_{\text{host}}(t)^2}}$$

Because SpaceX's post-2031 multi-terawatt buildout relies partially on reinvesting internal AI software cashflows ($\Delta K_{\text{rev}} \propto R_{\text{spx}}(t)^{0.56}$), clamping downstream macro extraction simultaneously throttles upstream orbital capex.

#### Operator 2 ($\beta$): Lessee Sparsity & RSI Escape (*Ding Breaks Geng*)

Mode A assumes terrestrial rivals pay $\pi(t) \in [3.5\times, 4.6\times]$ scarcity premiums to lease $u_0(t) \in [19\%, 35\%]$ of SpaceX's orbital fleet during 2028–2030, directly financing the infrastructure that starves them to $4\%$ lease share by 2034. Under Operator 2, any lease quote exceeding $\pi_{\text{thresh}} = 1.80\times$ triggers two endogenous responses proportional to excess premium $\Delta\pi(t) = \max(0, \pi(t) - 1.80)$:

1. **Price-Elastic Lease Defection:** Effective external orbital lease uptake contracts to $u_{\text{eff}}(t) = u_0(t) \exp(-\beta \cdot 0.72 \, \Delta\pi(t))$, dropping 2030 third-party orbital lease share from $35.0\%$ to **$4.7\%$** and severing the external rent-subsidy flywheel.
2. **Algorithmic Sparsity & Recursive Self-Improvement (RSI):** Compute scarcity redirects terrestrial R&D into fine-grained Mixture-of-Experts (MoE) low-active-parameter routing and recursive kernel optimization, compounding terrestrial effective compute efficiency:

$$E_{\text{RSI}}(t+1) = E_{\text{RSI}}(t) \left[ 1 + \beta \cdot 0.0085 \ln(1 + \Delta\pi(t)) \cdot (2.00 - \sigma_{\text{moat}}) \right]$$

#### Operator 3 ($\gamma$): Orbital Thermal & SEU Tomb Damping (*Fire Enters Tomb*)

In the vacuum of LEO, convective and evaporative cooling are identically zero. Every watt of chip Joule heat must be rejected via infrared thermal radiation governed by the **Stefan-Boltzmann law**:

$$q_{\text{net}} = 2 \varepsilon \sigma_{\text{SB}} T_{\text{rad}}^4 - q_{\text{env}}$$

With Stefan-Boltzmann constant $\sigma_{\text{SB}} = 5.670374419 \times 10^{-8}\ \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-4}$, double-sided radiator emissivity $\varepsilon = 0.88$, active two-phase coolant loop mean temperature $T_{\text{rad}} = 335\ \text{K}$ ($62^\circ\text{C}$, constrained by HBM refresh leakage and silicon junction reliability), and absorbed Earth IR/albedo/solar parasitic load $q_{\text{env}} = 240\ \text{W/m}^2$:

$$q_{\text{net}} = 1016.82\ \text{W/m}^2 \implies A_{\text{rad}} = 0.9835\ \text{km}^2\text{ per GW}$$

Scaling to ARK's $4,264\ \text{GW}$ orbital target would require **$>4,067\ \text{km}^2$** of deployed pumped-fluid radiator wings in LEO. Above $62\ \text{GW}$, view-factor self-heating avoidance, two-phase manifold pumping mass, and micrometeoroid/orbital-debris (MMOD) bumper shielding impose nonlinear payload-to-IT drag $D_{\text{thermal}}(K_{\text{spx}}) = 1 + \gamma [0.34 + 0.88(K_{\text{spx}}/62)^{0.71}]$. Concurrently, unserviceable LEO single-event upsets (SEUs), latchups, and South Atlantic Anomaly proton dose impose a $16\%$ checkpoint-rollback throughput penalty and elevate quarterly unserviceable hardware attrition by $+4.6\%/\text{quarter}$.

## 4. Key Audit Findings & Single-Operator Ablation

| Configuration | Knobs $(\alpha, \beta, \gamma)$ | SpaceX Wins (/81) | Central `S41` 2036 SpaceX GW | Central `S41` 2036 Industry Rev | Central `S41` 2036 SpaceX Rev |
| :-- | :-: | :-: | :-: | :-: | :-: |
| **Mode A (`ARK_Uncoupled`)** | `(0.0, 0.0, 0.0)` | **80 / 81 (98.8%)** | **4,264.0 GW** (88.5%) | **$68.80T** | **$42.08T** |
| Host GDP Clamp Only | `(1.0, 0.0, 0.0)` | 72 / 81 (88.9%) | 4,182.8 GW | $14.80T | $7.58T |
| Lessee RSI Escape Only | `(0.0, 1.0, 0.0)` | 73 / 81 (90.1%) | 3,971.5 GW | $68.80T | $35.56T |
| Vacuum Thermal + SEU Only | `(0.0, 0.0, 1.0)` | 11 / 81 (13.6%) | 726.2 GW | $68.80T | $15.35T |
| **Mode B (`Center5_Coupled_Lattice`)** | `(1.0, 1.0, 1.0)` | **0 / 81 (0.0%)** | **715.1 GW** (56.5%) | **$14.80T** | **$2.33T** |

* **Natural Emergence of the 1/81 Corner Loss in Mode A:** Without a single hardcoded scenario branch, the stock-flow competition equations naturally reproduce **80/81 SpaceX wins** under Mode A. The lone Mode A loss occurs at `S03` ($W = 1.0, \sigma_{\text{moat}} = 0.78, \chi = 0.10, g_{\text{terr}} = 0.44$), where rapid terrestrial grid growth delays SpaceX's compute crossover while high spillover, 10% customer churn lock-in, and early TAM saturation prevent revenue catch-up by `2036Q4`.
* **Super-Additive Coupled Collapse in Mode B:** While each operator individually degrades SpaceX's 2036 revenue or installed GW, closing all three feedback loops simultaneously eliminates the 11 residual extreme-corner wins left by thermal damping alone—collapsing SpaceX's win count from **80/81 to 0/81** and reducing central `S41` 2036 SpaceX AI software revenue by **94.5%** (`$42.08T -> $2.33T`).

## 5. Pre-Registered 2027–2028 Falsification Ledger (`FALSIFICATION_LEDGER.tsv`)

To prevent unfalsifiable 10-year curve fitting, both models are locked against three publicly observable 2027–2028 engineering and financial benchmarks exported in `FALSIFICATION_LEDGER.tsv`:

| ID | Cybernetic Palace Operator | 2027–2028 Observable Metric & Public Sources | Mode A (`ARK_Uncoupled`) Implied Bound | Mode B (`Center5_Coupled`) Predicted Bound | Falsification Trigger Against Mode B |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **FL-01** | **Li-9 Fire Enters Tomb** (Vacuum Thermal & SEU) | **Orbital Radiator & Pumped-Loop Dry-Mass Fraction** (FCC Space Bureau filings, FAA payload manifests, optical wingspan telemetry on $\ge 100\ \text{kW}$ nodes) | $< 20\%$ dry-mass share and $< 0.45\ \text{km}^2/\text{GW}$ radiator footprint | **$\ge 31\%$ dry-mass share** and **$\ge 0.90\ \text{km}^2/\text{GW}$** double-sided radiator area | Flight-proven $>100\ \text{MW}$ orbital cluster sustains full-load thermal equilibrium at $<20\%$ thermal dry-mass share without open-cycle mass loss |
| **FL-02** | **Dui-7 Ding Breaks Geng** (Lessee Sparsity & RSI) | **Frontier Active-Parameters-per-Benchmark-Score Annual Decay** (Epoch AI, Artificial Analysis, OpenAI/Anthropic/Google system cards) | $< 22\%/\text{yr}$ reduction in active parameters per iso-capability score | **$\ge 38\%/\text{yr}$ annual reduction** in active parameters per iso-capability score | Iso-capability active parameter count decays $<20\%/\text{yr}$ across 2027–2028 while frontier gains stay strictly dense-GW-bound |
| **FL-03** | **Kan-1 / Center-5 Flywheel** (Third-Party Lease Share) | **Rival Frontier Lab Long-Term Orbital Lease Share** (SEC 10-K/10-Q hyperscaler purchase obligations, audited take-or-pay disclosures) | **$19\%\text{–}35\%$** of SpaceX orbital GW leased to rivals at $3.5\times\text{–}4.6\times$ premium | **$\le 9\%$ external take-or-pay orbital lease share** once rent quotes exceed $1.8\times$ grid LCOE | OpenAI, Anthropic, or Google execute binding multi-year leases absorbing $\ge 19\%$ of SpaceX orbital GW at $\ge 3.0\times$ premium in 2028 |

## 6. Zero-Dependency Reproduction

```bash
# 1. Recompute 81_audit_matrix.json, 81_scenario_comparison.tsv, and FALSIFICATION_LEDGER.tsv
python ark_qimen_audit.py

# 2. Run deterministic standard-library verification suite (6 unit tests, 0 external packages)
python -m unittest discover -p "test_*.py" -v

# 3. Open index.html directly in any modern browser (offline, zero build step)
#    Use ?mode=a for ARK 80/81 Uncoupled Baseline or ?mode=b for Center-5 Coupled Lattice
```

## 7. Repository Manifest

* `ark_qimen_audit.py` — Pure Python 3.10+ standard-library 81-scenario 40-quarter dual-mode state machine.
* `test_ark_qimen_audit.py` — Deterministic `unittest` verification suite asserting bijection, TSV alignment, Stefan-Boltzmann constants, and anchor tolerances.
* `81_audit_matrix.json` — Full 81-scenario structured output, 9-palace topology graph, operator ablation matrix, and 40-quarter central `S41` trace.
* `81_scenario_comparison.tsv` — Strict column-aligned 81-row comparison table (`0` empty/null cells).
* `FALSIFICATION_LEDGER.tsv` — Pre-registered 2027–2028 empirical falsification criteria (`FL-01` through `FL-03`).
* `index.html` — Single-file Vanilla HTML/CSS/SVG/JS interactive cybernetic sandbox with real-time rotary damping knobs.
* `mode_a_ark_80of81.png` & `mode_b_coupled_collapse.png` — Minimal chunk-stripped (`IHDR`/`IDAT`/`IEND` only, zero EXIF) 3040×1720 visual comparison plates.
* `PREFLIGHT_UPSTREAM_CHECK.json` — Upstream GitHub verification snapshot against `ARKInvest/ARK-Invest-Mach-33-SpaceX-Valuation-Model`.
