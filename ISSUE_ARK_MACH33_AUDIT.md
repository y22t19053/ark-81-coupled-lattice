# Quantitative Feedback Audit on the December 15, 2026 81-Scenario Orbital AI Compute Simulation (Macro Value-Added Conservation, Lessee Sparsity Elasticity, and LEO Radiative Mass Scaling)

## Appreciation for ARK & Mach33's Open-Model Tradition

First, thank you to the ARK Invest research team, Mach33, and Brett Winton (`@wintonARK`) for maintaining this public valuation repository and explicitly noting in `README.md` that *"We will welcome all questions and constructive criticism and feedback."* Publishing transparent, falsifiable long-horizon Monte Carlo and scenario frameworks is exceedingly rare in institutional finance, and it elevates technical discourse across both aerospace engineering and AI economics.

Following Brett Winton's December 15, 2026 *Superintelligence & The Singularity* 81-scenario quarterly AI simulation (2027 Q1 – 2036 Q4)—and confirming via commit `e4953f6c7eb4` that an official spreadsheet or script extract for the new 81-scenario AI model has not yet been uploaded to this repository—I built a clean-room, zero-dependency Python 3.10+ discrete-time replication (`ark-81-coupled-lattice`) calibrated to the published baseline anchors:

* **Exogenous $3^4 = 81$ Grid:** `wage_cap_multiple` $\in \{1.0, 4.0, 12.0\}$, `spillover_factor` $\in \{0.78, 1.00, 1.15\}$, `annual_churn_rate` $\in \{0.10, 0.20, 0.35\}$, and `terrestrial_cagr` $\in \{0.18, 0.28, 0.44\}$.
* **Mode A (`ARK_Uncoupled`) Replication:** SpaceX scales from `13.0 GW` at 2027 Q4 to `4,264.0 GW` by 2036 Q4 (`88.5%` global compute share in central scenario `S41`), applying the `3.6x` performance multiplier per cumulative training doubling and the `19%–35%` (2028–2030) $\to$ `4%` (2034) rival orbital lease curve at `3.5x–4.6x` scarcity multiples. Without hardcoded scenario branches, the stock-flow model reproduces **80/81 SpaceX wins** (with the sole loss at the high-terr-CAGR, high-spillover, low-churn, $1\times$ wage-cap corner `S03`), a modal 2033–2034 overtake window, and **$42.08T** in SpaceX 2036 AI software revenue out of a **$68.80T** industry total in `S41`.

## Three Closed-Loop Coupling Questions for the Next Model Revision

When the 80/81 open-loop baseline is closed under three physical and macroeconomic negative-feedback operators (`Mode B`), the win distribution exhibits high structural sensitivity (shifting from `80/81` down to `11/81` under LEO radiative + radiation damping alone, and `0/81` when all three feedback loops close simultaneously). I would be very grateful for the authors' perspective on how the internal 81-scenario workbook treats these three couplings:

### 1. Macroeconomic Value-Added Conservation vs. $68.8T Enterprise AI Spend

In central scenario `S41` ($4\times$ wage cap), annual enterprise AI software sales reach **$68.8T** by 2036 (and exceed **$180T** in the $12\times$ corner). Against a 2027 world GDP base of ~$122T compounding at 3.5%–4.0% annually ($Y_{2036} \approx \$174\text{T}$–$\$181\text{T}$), $68.8T implies that external AI software billings absorb roughly **38% of gross world output**—exceeding aggregate global corporate net operating surplus.

* **Question 1:** Does the internal 81-scenario model feed AI productivity gains endogenously back into an expanding real GDP numerator (e.g., 12%–18% annual real global GDP growth during 2030–2036), or is enterprise AI spend modeled as an uncoupled logistic share of a static wage multiple? When a smooth host-GDP carrying ceiling ($C_{\text{host}} = 8.8\% \, Y_t \approx \$15.3\text{T}$ in 2036) is coupled back to internal AI capex reinvestment, SpaceX's 2036 central revenue drops from `$42.08T` to `$7.58T` even before orbital physics constraints are applied.

### 2. Cross-Price Elasticity of Lessee Algorithmic Sparsity Above 1.8x Lease Multiples

In the baseline trajectory, rival terrestrial labs lease 19%–35% of SpaceX's orbital capacity during 2028–2030 at 3.5x–4.6x cost multiples, effectively funding SpaceX's Starship deployment flywheel prior to the 2031–2034 clawback to 4%.

* **Question 2:** In the simulation, is rival compute demand price-inelastic with respect to the 3.5x–4.6x orbital lease premium? Empirically, acute compute pricing pressure accelerates architectural sparsity (fine-grained MoE active-parameter reduction, sub-quadratic attention, and kernel-level recursive optimization). If excess lease premiums ($\pi > 1.8\times$) induce both price-elastic lease defection ($u_{\text{eff}} = u_0 e^{-0.72(\pi - 1.8)}$, reducing 2030 external lease uptake from `35.0%` to `4.7%`) and modest quarterly active-parameter efficiency gains among terrestrial labs, the 2028–2030 rent-subsidy capex bridge contracts sharply.

### 3. Stefan-Boltzmann Vacuum Radiator Mass Scaling ($P = 2\varepsilon\sigma A T^4$) and Unserviceable LEO SEU Attrition

Unlike terrestrial clusters cooled by atmospheric convection and evaporative towers, LEO orbital compute nodes can reject chip Joule heat solely via infrared radiation. At a silicon/HBM-compatible coolant loop mean temperature of $T_{\text{rad}} = 335\ \text{K}$ ($62^\circ\text{C}$), double-sided emissivity $\varepsilon = 0.88$, and absorbed Earth IR/albedo/solar parasitic flux $q_{\text{env}} = 240\ \text{W/m}^2$:

$$q_{\text{net}} = 2(0.88)(5.6704 \times 10^{-8})(335)^4 - 240 \approx 1016.8\ \text{W/m}^2 \implies 0.9835\ \text{km}^2\text{ of double-sided radiator area per GW}$$

Reaching `4,264 GW` in orbit therefore requires **$>4,067\ \text{km}^2$** of active pumped two-phase radiator wings. Above ~60 GW, avoiding infrared view-factor self-heating, sustaining long-loop pumping pressure drops, and armoring fluid manifolds against micrometeoroid/orbital-debris (MMOD) punctures cause thermal + structural dry-mass share to climb nonlinearly, while unserviceable LEO single-event upsets (SEUs) and total ionizing dose (TID) accelerate node depreciation relative to hot-swappable terrestrial racks.

* **Question 3:** What specific radiator operating temperature $T_{\text{rad}}$ (K), specific radiator areal density ($\text{kg/m}^2$ including pumped coolant loops and MMOD shielding), and annual unserviceable LEO chip attrition rate are assumed in the orbital LCOE parity calculation for 2028–2036?

## Pre-Registered 2027–2028 Empirical Benchmarks

To make this comparison constructively testable in the near term rather than waiting until 2036, we summarized three 2027–2028 public observables that cleanly separate the uncoupled (`80/81`) and coupled regimes:

| Benchmark ID | 2027–2028 Public Observable | Uncoupled (`80/81`) Regime | Coupled Lattice Regime |
| :-- | :-- | :-- | :-- |
| **FL-01** | Thermal radiator + MMOD dry-mass fraction on $\ge 100\ \text{kW}$ orbital compute nodes (FCC/FAA filings) | $< 20\%$ dry-mass share; $< 0.45\ \text{km}^2/\text{GW}$ | $\ge 31\%$ dry-mass share; $\ge 0.90\ \text{km}^2/\text{GW}$ at $335\ \text{K}$ |
| **FL-02** | Annual reduction in active parameters per iso-capability frontier benchmark score (Epoch AI / system cards) | $< 22\%/\text{yr}$ active-compute decay | $\ge 38\%/\text{yr}$ via sparse MoE & kernel optimization under compute scarcity |
| **FL-03** | Rival frontier lab binding take-or-pay orbital compute lease share in 2028 (SEC 10-K/10-Q commitments) | $19\%\text{–}35\%$ leased at $\ge 3.5\times$ premium | $\le 9\%$ external lease share above $1.8\times$ terrestrial grid parity |

If the team plans to release an updated workbook or Python extract for the 81-scenario AI simulation, we would be delighted to align our parameter calibration directly against your official cell definitions. Thank you again for sharing your research openly with the community.

Respectfully,  
**Jason Yao**  
Independent Researcher
