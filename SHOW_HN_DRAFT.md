# Show HN Draft

**Title:** Show HN: Zero-dependency 81-scenario audit of ARK's 4,264 GW SpaceX orbital AI model

**Body:**

Hi HN,

Earlier this week (Dec 15), ARK Invest's Brett Winton released an 81-scenario quarterly AI simulation (2027 Q1 – 2036 Q4) projecting that SpaceX scales from 13 GW of AI compute in late 2027 to 4,264 GW by 2036 (86%–90% of global compute), overtakes OpenAI/Anthropic/Google in 80 out of 81 scenarios, and captures ~$42T/yr out of a $68.8T/yr enterprise AI software market.

Because the official 81-scenario script hasn't been pushed to ARK's Mach-33 SpaceX valuation GitHub repo yet, I built a clean-room, zero-dependency Python 3.10+ state machine (`ark_qimen_audit.py`) and a single-file Vanilla HTML/SVG/JS cybernetic sandbox (`index.html`) to replicate the 80/81 baseline and stress-test what happens when three missing physical and economic negative-feedback loops are closed.

What is inside (0 external packages, MIT licensed):

1. Exact Open-Loop Replication (`Mode A`, knobs = `0, 0, 0`):
Across the $3^4 = 81$ exogenous grid (`wage_cap_multiple` in `[1, 4, 12]`, `spillover_factor` in `[0.78, 1.00, 1.15]`, `annual_churn_rate` in `[0.10, 0.20, 0.35]`, `terrestrial_cagr` in `[0.18, 0.28, 0.44]`), stock-flow competition with a 3.6x training-doubling multiplier and SpaceX's 2028–2030 rival orbital leasing flywheel (19%–35% leased at 3.5x–4.6x premium, clawed back to 4% by 2034) naturally produces 80/81 SpaceX wins without hardcoded scenario branches. The lone Mode A loss emerges at `S03` (1x wage cap, 0.78 high spillover, 10% sticky churn, 44% terrestrial grid CAGR).

2. Closed-Loop 9-Node Coupled Lattice (`Mode B`, knobs = `1, 1, 1`):
Modeled as a 9-node directed negative-feedback graph inspired by the Uncollapsed Center-5 (*zhongwu bu ji kun*) discrete conservation topology, closing three physical/economic operators shifts the outcome dramatically:
   - **Host GDP Carrying Clamp (`alpha`):** Prevents enterprise AI software revenue ($68.8T–$185T uncoupled) from extracting 38% to >100% of projected 2036 global GDP (~$174T), softly clamping net macro software spend near 8.8% of world GDP (~$14.8T) and throttling downstream capex reinvestment (`80/81 -> 72/81` alone; central SpaceX revenue `$42.08T -> $7.58T`).
   - **Lessee Sparsity & RSI Escape (`beta`):** In an adversarial market, OpenAI/Anthropic/Google do not passively pay 3.5x–4.6x rent multiples to fund a competitor's orbital monopoly. Above a 1.8x lease premium threshold, price elasticity cuts 2030 rival orbital lease uptake from 35.0% to 4.7% while accelerating sparse MoE active-parameter decay on terrestrial grids (`80/81 -> 73/81` alone).
   - **Stefan-Boltzmann Vacuum Radiator & LEO SEU Drag (`gamma`):** In LEO vacuum, zero convection means every watt of chip heat must exit via $q_{\text{net}} = 2\varepsilon\sigma T^4 - q_{\text{env}}$. At a chip/HBM-safe coolant loop temperature of 335 K (62 C) and $\varepsilon = 0.88$ minus 240 W/m^2 Earth IR/albedo load, net rejection is ~1.017 kW/m^2—requiring **0.983 km^2 of active two-phase radiator wings per GW** (>4,067 km^2 for 4,264 GW), plus nonlinear MMOD shielding mass and unserviceable LEO single-event upset (SEU) node attrition (`80/81 -> 11/81` alone, and **`0/81`** when combined with `alpha` and `beta`).

3. Pre-Registered 2027–2028 Falsification Ledger (`FALSIFICATION_LEDGER.tsv`):
Instead of arguing about 2036, the repo locks three near-term 2027–2028 observables that can falsify either model: (1) thermal + MMOD dry-mass fraction on >=100 kW orbital compute filings (<20% vs >=31%), (2) annual active-parameter decay per iso-capability benchmark score (<22%/yr vs >=38%/yr), and (3) rival frontier lab binding orbital lease uptake in 2028 (>=19% vs <=9%).

You can drag the three brass rotary damping knobs (`alpha`, `beta`, `gamma`) in the single-file `index.html` sandbox to watch all 81 scenarios and 40-quarter compute/revenue trajectories recompute in real time (<3 ms, zero dependencies), or run `python ark_qimen_audit.py` locally.

Feedback, thermodynamic critiques (e.g., droplet/liquid-metal radiator assumptions at higher junction temperatures), and elasticity challenges are very welcome!

— Jason Yao (Independent Researcher)
