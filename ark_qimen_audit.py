#!/usr/bin/env python3
"""
ark_qimen_audit.py
==================
Zero-dependency 81-scenario (3^4) discrete-time cybernetic state machine (2027 Q1 - 2036 Q4)
auditing ARK Invest's December 15, 2026 SpaceX orbital AI compute simulation ("Mode A: ARK_Uncoupled")
against a closed-loop Flying-Palace Uncollapsed Center-5 ("zhongwu bu ji kun") 9-node negative-feedback
coupled lattice ("Mode B: Center5_Coupled_Lattice").

Author: Jason Yao (Independent Researcher)
License: MIT
Python: 3.10+ (pure standard library, zero third-party dependencies)
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

# Exogenous 3^4 = 81 scenario grid
WAGE_CAP_MULTIPLES: Tuple[float, ...] = (1.0, 4.0, 12.0)
SPILLOVER_FACTORS: Tuple[float, ...] = (0.78, 1.00, 1.15)
ANNUAL_CHURN_RATES: Tuple[float, ...] = (0.10, 0.20, 0.35)
TERRESTRIAL_CAGRS: Tuple[float, ...] = (0.18, 0.28, 0.44)

# Fundamental thermodynamic & orbital physics constants (SI units)
STEFAN_BOLTZMANN_SIGMA: float = 5.670374419e-8  # W * m^-2 * K^-4
RADIATOR_EMISSIVITY: float = 0.88               # Double-sided high-emissivity IR coating
RADIATOR_TEMP_K: float = 335.0                  # ~62 C active two-phase coolant loop mean temp
ORBITAL_IR_ALBEDO_LOAD_WM2: float = 240.0       # Absorbed Earth IR + albedo + solar parasitic flux
NET_RADIATIVE_FLUX_WM2: float = (
    2.0 * RADIATOR_EMISSIVITY * STEFAN_BOLTZMANN_SIGMA * (RADIATOR_TEMP_K ** 4)
    - ORBITAL_IR_ALBEDO_LOAD_WM2
)  # ~1016.82 W/m^2 net double-sided heat rejection in LEO vacuum
RADIATOR_KM2_PER_GW: float = (1.0e9 / NET_RADIATIVE_FLUX_WM2) / 1.0e6  # ~0.9835 km^2 per GW

# ARK December 15, 2026 baseline anchors
TRAINING_DOUBLING_MULTIPLIER: float = 3.6  # Cumulative training doubling performance multiplier
TERRESTRIAL_RIVAL_SPLITS: Tuple[float, float, float] = (0.43, 0.31, 0.26)  # OpenAI, Anthropic, Google

# Planned orbital compute lease fraction & scarcity premium schedule (2027-2036)
LEASE_SHARE_SCHEDULE: Dict[int, float] = {
    2027: 0.12,
    2028: 0.19,
    2029: 0.27,
    2030: 0.35,
    2031: 0.25,
    2032: 0.15,
    2033: 0.08,
    2034: 0.04,
    2035: 0.04,
    2036: 0.04,
}
LEASE_PREMIUM_SCHEDULE: Dict[int, float] = {
    2027: 2.30,
    2028: 3.50,
    2029: 4.10,
    2030: 4.60,
    2031: 4.10,
    2032: 3.50,
    2033: 2.80,
    2034: 2.20,
    2035: 2.00,
    2036: 1.90,
}

LEASE_ESCAPE_THRESHOLD: float = 1.80  # Lessee RSI & sparsity escape threshold multiple


@dataclass(frozen=True)
class CouplingDampers:
    """Continuous control knobs in [0.0, 1.0+] for the three Center-5 cybernetic operators."""
    host_clamp_alpha: float = 0.0    # Operator 1: Center-5 Host Vessel GDP Clamp
    lessee_escape_beta: float = 0.0  # Operator 2: Lessee Sparsity & RSI Escape
    thermal_seu_gamma: float = 0.0   # Operator 3: Orbital Thermal & SEU Tomb Damping


NINE_PALACE_TOPOLOGY: Dict[str, object] = {
    "tradition": "Flying-Palace Qimen Dunjia — Uncollapsed Center-5 (Feipan Zhongwu Bu Ji Kun)",
    "cybernetic_principle": (
        "Unlike Rotating-Palace reductions that collapse Palace 5 into Palace 2 (open-loop TAM extrapolation), "
        "the Flying-Palace lattice retains Center-5 as an independent macroeconomic conservation node bounding "
        "all eight peripheral compute, capital, algorithmic, and thermodynamic state transitions."
    ),
    "nodes": [
        {"palace": 5, "trigram": "Center-5 (Wu/Ji Earth)", "role": "Host Macroeconomic GDP Vessel (Y_t)", "anchored": True},
        {"palace": 1, "trigram": "Kan-1 (Water)", "role": "Orbital Lease Cashflow Flywheel (F_lease)", "anchored": False},
        {"palace": 2, "trigram": "Kun-2 (Earth)", "role": "Terrestrial Triad Grid Compute (K_terr)", "anchored": False},
        {"palace": 3, "trigram": "Zhen-3 (Thunder)", "role": "Starship Orbital Deployment Cadence (L_cadence)", "anchored": False},
        {"palace": 4, "trigram": "Xun-4 (Wind)", "role": "Model Distillation & Spillover Diffusion (sigma_moat)", "anchored": False},
        {"palace": 6, "trigram": "Qian-6 (Heaven)", "role": "SpaceX Orbital Compute Constellation (K_spx)", "anchored": False},
        {"palace": 7, "trigram": "Dui-7 (Ding Breaks Geng)", "role": "Lessee MoE Sparsity & RSI Escape (E_rsi)", "anchored": False},
        {"palace": 8, "trigram": "Gen-8 (Mountain)", "role": "Enterprise Workflow Switching Friction (1 - churn)", "anchored": False},
        {"palace": 9, "trigram": "Li-9 (Fire Enters Tomb)", "role": "Vacuum Stefan-Boltzmann Radiator & SEU Tomb Drag", "anchored": False},
    ],
    "directed_couplings": [
        {"from": 5, "to": 6, "type": "negative_clamp", "operator": "Center-5 Host Vessel Clamp (alpha)"},
        {"from": 1, "to": 7, "type": "price_pressure", "operator": "Premium > 1.8x triggers Lessee RSI Escape (beta)"},
        {"from": 7, "to": 1, "type": "negative_feedback", "operator": "Sparsity cuts external orbital GW lease demand"},
        {"from": 7, "to": 2, "type": "efficiency_boost", "operator": "Active-parameter decay amplifies terrestrial GW"},
        {"from": 6, "to": 9, "type": "nonlinear_load", "operator": ">60 GW double-sided radiator & MMOD mass penalty"},
        {"from": 9, "to": 6, "type": "tomb_damping", "operator": "Stefan-Boltzmann payload drag + LEO SEU attrition (gamma)"},
    ],
}


def quarter_label(t: int) -> str:
    return f"{2027 + (t // 4)}Q{(t % 4) + 1}"


def simulate_trajectory(
    wage_cap_multiple: float,
    spillover_factor: float,
    annual_churn_rate: float,
    terrestrial_cagr: float,
    dampers: CouplingDampers,
    record_quarterly: bool = False,
) -> Dict[str, object]:
    """Simulate 40 quarters (2027 Q1 .. 2036 Q4) for a single exogenous cell under given dampers."""
    alpha = dampers.host_clamp_alpha
    beta = dampers.lessee_escape_beta
    gamma = dampers.thermal_seu_gamma

    # SpaceX starts at 6.40 GW in 2027 Q1 and reaches 13.00 GW at 2027 Q4 (t=3)
    k_spx = 6.40
    q_terr_growth = (1.0 + terrestrial_cagr) ** 0.25
    k_terr_0 = 46.0 / (q_terr_growth ** 3)  # 46.0 GW terrestrial triad at 2027 Q4

    e_rsi = 1.0
    cum_spx = 2.8
    cum_rivals = [388.0 * split for split in TERRESTRIAL_RIVAL_SPLITS]

    prev_ind_rev = 0.48
    revs: Dict[str, float] = {
        "spacex": 0.015,
        "openai": 0.465 * TERRESTRIAL_RIVAL_SPLITS[0],
        "anthropic": 0.465 * TERRESTRIAL_RIVAL_SPLITS[1],
        "google": 0.465 * TERRESTRIAL_RIVAL_SPLITS[2],
    }

    churn_q = 1.0 - ((1.0 - annual_churn_rate) ** 0.25)
    overtake_year: int | None = None
    k_spx_2027q4 = 0.0
    lease_share_2030 = 0.0
    rad_mass_frac_2028 = 0.0
    lease_accumulator = 0.0
    quarterly_trace: List[Dict[str, object]] = []

    for t in range(40):
        year = 2027 + (t // 4)
        u_plan = LEASE_SHARE_SCHEDULE[year]
        prem = LEASE_PREMIUM_SCHEDULE[year]
        excess_prem = max(0.0, prem - LEASE_ESCAPE_THRESHOLD)

        # Operator 2: Lessee Sparsity & RSI Escape (Ding breaks Geng)
        u_eff = u_plan * math.exp(-beta * 0.72 * excess_prem)
        if t >= 4 and beta > 0.0 and excess_prem > 0.0:
            rsi_step = 1.0 + beta * 0.0085 * math.log(1.0 + excess_prem) * (2.00 - spillover_factor)
            e_rsi *= rsi_step

        k_grid = k_terr_0 * (q_terr_growth ** t)
        orbital_frac = 0.22 if t < 4 else min(0.97, 0.32 + 0.022 * (t - 3))

        # Operator 3 (runtime component): SEU checkpoint rollback overhead on unshielded LEO nodes
        eta_seu = 1.0 - (0.16 * gamma * orbital_frac)
        leased_gw = u_eff * k_spx * eta_seu
        spx_self_gw = (1.0 - u_eff) * k_spx * eta_seu

        # Dry-mass fraction of active pumped two-phase radiator wings + MMOD shielding
        base_rad_mass_frac = 0.17
        coupled_rad_mass_frac = min(0.76, 0.31 + 0.14 * math.log1p(k_spx / 25.0))
        rad_mass_frac = (1.0 - gamma) * base_rad_mass_frac + gamma * coupled_rad_mass_frac

        if t == 3:
            k_spx_2027q4 = k_spx
        if t == 7:
            rad_mass_frac_2028 = rad_mass_frac
        if t == 15:
            lease_share_2030 = u_eff

        # Cumulative effective training compute & 3.6x doubling performance multiplier
        cum_spx += spx_self_gw * 0.25
        eff_terr_pool = k_grid * e_rsi + leased_gw
        for idx, split in enumerate(TERRESTRIAL_RIVAL_SPLITS):
            cum_rivals[idx] += (eff_terr_pool * split) * 0.25

        c_ref = 16.0
        doublings_spx = math.log2(1.0 + cum_spx / c_ref)
        doublings_riv = [math.log2(1.0 + c / c_ref) for c in cum_rivals]

        log36 = math.log(TRAINING_DOUBLING_MULTIPLIER)
        moat_exp = spillover_factor ** 1.55
        log_q_spx = moat_exp * doublings_spx * log36
        log_q_riv = [moat_exp * d * log36 for d in doublings_riv]

        # Distillation & open-research spillover pulls trailing models partially toward frontier
        max_lq = max([log_q_spx] + log_q_riv)
        diff_rate = max(0.0, 1.18 - spillover_factor) * 0.62
        log_q_spx = (1.0 - diff_rate) * log_q_spx + diff_rate * max_lq
        log_q_riv = [(1.0 - diff_rate) * lq + diff_rate * max_lq for lq in log_q_riv]

        # Logit enterprise contract choice across the 4 frontier labs
        theta = 1.055
        all_logs = [log_q_spx] + log_q_riv
        m_max = max(all_logs)
        weights = [math.exp(theta * (lq - m_max)) for lq in all_logs]
        w_sum = sum(weights)
        shares_star = [w / w_sum for w in weights]

        # Uncoupled enterprise AI software TAM ($T annualized)
        wage_base_t = 16.0 * ((1.033) ** (t / 4.0))
        t_mid = 18.9 + 3.78996 * math.log(wage_cap_multiple)
        adoption = 1.0 / (1.0 + math.exp(-0.25 * (t - t_mid)))
        ind_rev_unc = 0.48 + wage_base_t * (wage_cap_multiple ** 0.92) * 0.8903 * adoption

        # Operator 1: Center-5 Host Vessel GDP Clamp (prevents child draining mother GDP)
        host_gdp = 122.0 * ((1.036) ** (t / 4.0))
        host_cap = 0.088 * host_gdp
        clamped_rev = (ind_rev_unc * host_cap) / math.sqrt((ind_rev_unc ** 2) + (host_cap ** 2))
        ind_rev = (1.0 - alpha) * ind_rev_unc + alpha * clamped_rev

        # Exact conservation stock-flow enterprise revenue recursion
        scale_keep = min(1.0, ind_rev / max(1e-9, prev_ind_rev))
        retained_total = (1.0 - churn_q) * prev_ind_rev * scale_keep
        contestable = max(0.0, ind_rev - retained_total)

        for k_idx, key in enumerate(("spacex", "openai", "anthropic", "google")):
            revs[key] = (1.0 - churn_q) * revs[key] * scale_keep + contestable * shares_star[k_idx]
        prev_ind_rev = ind_rev

        top_rival_rev = max(revs["openai"], revs["anthropic"], revs["google"])
        if revs["spacex"] > top_rival_rev:
            if overtake_year is None:
                overtake_year = year
        else:
            overtake_year = None

        k_global_t = k_spx + k_grid * 1.30
        if record_quarterly:
            quarterly_trace.append({
                "quarter": quarter_label(t),
                "spacex_gw": round(k_spx, 3),
                "terrestrial_triad_gw": round(k_grid, 3),
                "global_compute_share": round(k_spx / k_global_t, 4),
                "effective_lease_share": round(u_eff, 4),
                "industry_ai_rev_t": round(ind_rev, 3),
                "spacex_ai_rev_t": round(revs["spacex"], 3),
                "top_rival_ai_rev_t": round(top_rival_rev, 3),
                "radiator_area_km2": round(k_spx * orbital_frac * RADIATOR_KM2_PER_GW, 3),
                "lessee_rsi_multiplier": round(e_rsi, 4),
            })

        # State transition t -> t + 1 for SpaceX compute infrastructure
        if t < 39:
            if t < 3:
                k_spx += 2.20
            else:
                dt_orb = t - 3
                lease_profit_idx = u_eff * max(0.0, prem - 1.0) * k_spx
                lease_accumulator = 0.91 * lease_accumulator + 0.085 * lease_profit_idx

                starship_cadence_gw = 0.4521 * ((1.238) ** dt_orb)
                lease_flywheel_gw = 0.42 * lease_accumulator
                rev_reinvest_gw = 1.65 * (max(0.0, revs["spacex"]) ** 0.56)
                gross_add = starship_cadence_gw + lease_flywheel_gw + rev_reinvest_gw

                # Operator 3 (structural & attrition component): Stefan-Boltzmann radiator drag + SEU tomb loss
                thermal_drag = 1.0 + gamma * (0.34 + 0.88 * ((k_spx / 62.0) ** 0.71))
                dep_rate = 0.025 + gamma * 0.046 * orbital_frac
                k_spx = max(1.0, k_spx * (1.0 - dep_rate) + (gross_add / thermal_drag))

    top_rival_final = max(revs["openai"], revs["anthropic"], revs["google"])
    k_global_final = k_spx + k_grid * 1.30
    spx_wins = revs["spacex"] > top_rival_final

    return {
        "spacex_wins": spx_wins,
        "winner_label": "SPACEX" if spx_wins else "TERRESTRIAL_FRONTIER",
        "overtake_year": overtake_year,
        "spacex_2027q4_gw": round(k_spx_2027q4, 3),
        "spacex_2036q4_gw": round(k_spx, 3),
        "terrestrial_triad_2036q4_gw": round(k_grid, 3),
        "spacex_global_compute_share_2036": round(k_spx / k_global_final, 4),
        "industry_ai_rev_2036_t": round(prev_ind_rev, 3),
        "spacex_ai_rev_2036_t": round(revs["spacex"], 3),
        "top_rival_ai_rev_2036_t": round(top_rival_final, 3),
        "spacex_rev_share_2036": round(revs["spacex"] / max(1e-9, prev_ind_rev), 4),
        "orbital_radiator_area_2036_km2": round(k_spx * 0.97 * RADIATOR_KM2_PER_GW, 3),
        "radiator_dry_mass_fraction_2028": round(rad_mass_frac_2028, 4),
        "effective_lease_share_2030": round(lease_share_2030, 4),
        "lessee_rsi_multiplier_2036": round(e_rsi, 4),
        "quarterly_trace": quarterly_trace,
    }


def build_falsification_ledger_rows() -> List[Dict[str, str]]:
    """Pre-registered 2027-2028 observable falsification benchmarks (Gate 2 requirement)."""
    return [
        {
            "metric_id": "FL-01",
            "qimen_palace_operator": "Li-9 Fire Enters Tomb (Orbital Thermal & SEU Tomb Damping)",
            "observable_metric": "Orbital Thermal Radiator & Pumped-Loop Dry-Mass Fraction",
            "observation_window": "2027Q1-2028Q4",
            "public_verification_sources": (
                "FCC Space Bureau orbital data-center constellation filings; FAA payload mass manifests; "
                "optical satellite brightness/wingspan telemetry (>=100 kW IT class satellites)"
            ),
            "mode_a_ark_uncoupled_bound": "<0.20 dry-mass share and <0.45 km2/GW effective radiator footprint",
            "mode_b_coupled_predicted_bound": ">=0.31 dry-mass share and >=0.90 km2/GW double-sided radiator area (P=2*eps*sigma*A*T^4)",
            "falsifies_mode_b_if": "Flight-proven >100 MW orbital compute cluster achieves sustained full-load thermal equilibrium at <0.20 thermal dry-mass fraction without evaporative mass loss",
            "falsifies_mode_a_if": "Deployed 2027-2028 orbital compute nodes require >=0.31 thermal/MMOD dry-mass fraction or exhibit >10%/yr unserviceable SEU/TID node attrition",
        },
        {
            "metric_id": "FL-02",
            "qimen_palace_operator": "Dui-7 Ding Breaks Geng (Lessee Sparsity & RSI Escape)",
            "observable_metric": "Frontier Active-Parameters-per-Benchmark-Score Annual Decay Slope",
            "observation_window": "2027Q1-2028Q4",
            "public_verification_sources": (
                "Epoch AI Open Model & Frontier Compute Database; Artificial Analysis inference telemetry; "
                "OpenAI / Anthropic / Google technical system cards"
            ),
            "mode_a_ark_uncoupled_bound": "<22% annual reduction in active parameters per iso-capability frontier score (brute-force dense scaling lock)",
            "mode_b_coupled_predicted_bound": ">=38% annual reduction in active parameters per iso-capability score via fine-grained MoE routing & recursive kernel/code self-improvement",
            "falsifies_mode_b_if": "Iso-capability active parameter count decays <20%/yr across 2027-2028 while frontier progress remains strictly proportional to raw GW-hours",
            "falsifies_mode_a_if": "Terrestrial labs achieve >=38%/yr iso-capability active-compute reduction whenever external compute lease quotes exceed 1.8x terrestrial cost parity",
        },
        {
            "metric_id": "FL-03",
            "qimen_palace_operator": "Kan-1 / Center-5 Flywheel Severance (Third-Party Orbital Lease Share)",
            "observable_metric": "Third-Party Frontier Lab Long-Term Orbital Compute Lease Share",
            "observation_window": "2027Q4-2028Q4",
            "public_verification_sources": (
                "Hyperscaler SEC Form 10-K/10-Q purchase commitments (Alphabet, Microsoft, Amazon); "
                "audited multi-year take-or-pay orbital compute capacity disclosures"
            ),
            "mode_a_ark_uncoupled_bound": "19%-35% of SpaceX orbital compute leased to rival frontier labs at 3.5x-4.6x cost-plus premium",
            "mode_b_coupled_predicted_bound": "<=9% external take-or-pay orbital lease share once quoted lease multiple exceeds 1.8x terrestrial grid LCOE",
            "falsifies_mode_b_if": "OpenAI, Anthropic, or Google execute binding multi-year leases absorbing >=19% of SpaceX orbital GW at >=3.0x premium multiple during 2028",
            "falsifies_mode_a_if": "External rival lease uptake stays <=9% of SpaceX capacity in 2028, starving the external rent-subsidy capex flywheel prior to 2030",
        },
    ]


def run_full_audit(out_dir: Path) -> Dict[str, object]:
    """Execute 81-scenario dual-lattice audit and export JSON + strict TSV artifacts."""
    out_dir.mkdir(parents=True, exist_ok=True)
    mode_a_dampers = CouplingDampers(0.0, 0.0, 0.0)
    mode_b_dampers = CouplingDampers(1.0, 1.0, 1.0)

    scenarios: List[Dict[str, object]] = []
    tsv_rows: List[Dict[str, object]] = []

    grid_iter = list(itertools.product(
        enumerate(WAGE_CAP_MULTIPLES),
        enumerate(SPILLOVER_FACTORS),
        enumerate(ANNUAL_CHURN_RATES),
        enumerate(TERRESTRIAL_CAGRS),
    ))

    for idx, ((wi, w_cap), (si, spill), (ci, churn), (ti, terr_cagr)) in enumerate(grid_iter, start=1):
        scen_id = f"S{idx:02d}"
        grid_row = wi * 3 + si  # 0..8 (Wage Cap x Spillover)
        grid_col = ci * 3 + ti  # 0..8 (Annual Churn x Terrestrial CAGR)
        is_central = (wi == 1 and si == 1 and ci == 1 and ti == 1)  # S41: (4.0, 1.00, 0.20, 0.28)

        res_a = simulate_trajectory(w_cap, spill, churn, terr_cagr, mode_a_dampers, record_quarterly=is_central)
        res_b = simulate_trajectory(w_cap, spill, churn, terr_cagr, mode_b_dampers, record_quarterly=is_central)
        flipped = bool(res_a["spacex_wins"]) != bool(res_b["spacex_wins"])

        rec = {
            "scenario_id": scen_id,
            "grid_row": grid_row,
            "grid_col": grid_col,
            "exogenous": {
                "wage_cap_multiple": w_cap,
                "spillover_factor": spill,
                "annual_churn_rate": churn,
                "terrestrial_cagr": terr_cagr,
            },
            "mode_a_ark_uncoupled": {k: v for k, v in res_a.items() if k != "quarterly_trace"},
            "mode_b_center5_coupled": {k: v for k, v in res_b.items() if k != "quarterly_trace"},
            "regime_flipped": flipped,
        }
        if is_central:
            rec["central_quarterly_trace"] = {
                "mode_a_ark_uncoupled": res_a["quarterly_trace"],
                "mode_b_center5_coupled": res_b["quarterly_trace"],
            }
        scenarios.append(rec)

        tsv_rows.append({
            "scenario_id": scen_id,
            "grid_row": grid_row,
            "grid_col": grid_col,
            "wage_cap_multiple": f"{w_cap:.2f}",
            "spillover_factor": f"{spill:.2f}",
            "annual_churn_rate": f"{churn:.2f}",
            "terrestrial_cagr": f"{terr_cagr:.2f}",
            "mode_a_winner": str(res_a["winner_label"]),
            "mode_a_overtake_year": str(res_a["overtake_year"]) if res_a["overtake_year"] is not None else "NEVER",
            "mode_a_spx_2027q4_gw": f"{res_a['spacex_2027q4_gw']:.3f}",
            "mode_a_spx_2036q4_gw": f"{res_a['spacex_2036q4_gw']:.3f}",
            "mode_a_spx_compute_share": f"{res_a['spacex_global_compute_share_2036']:.4f}",
            "mode_a_industry_rev_2036_t": f"{res_a['industry_ai_rev_2036_t']:.3f}",
            "mode_a_spx_rev_2036_t": f"{res_a['spacex_ai_rev_2036_t']:.3f}",
            "mode_a_top_rival_rev_2036_t": f"{res_a['top_rival_ai_rev_2036_t']:.3f}",
            "mode_b_winner": str(res_b["winner_label"]),
            "mode_b_overtake_year": str(res_b["overtake_year"]) if res_b["overtake_year"] is not None else "NEVER",
            "mode_b_spx_2036q4_gw": f"{res_b['spacex_2036q4_gw']:.3f}",
            "mode_b_spx_compute_share": f"{res_b['spacex_global_compute_share_2036']:.4f}",
            "mode_b_industry_rev_2036_t": f"{res_b['industry_ai_rev_2036_t']:.3f}",
            "mode_b_spx_rev_2036_t": f"{res_b['spacex_ai_rev_2036_t']:.3f}",
            "mode_b_top_rival_rev_2036_t": f"{res_b['top_rival_ai_rev_2036_t']:.3f}",
            "mode_b_radiator_area_km2": f"{res_b['orbital_radiator_area_2036_km2']:.3f}",
            "mode_b_lease_share_2030": f"{res_b['effective_lease_share_2030']:.4f}",
            "mode_b_rsi_mult_2036": f"{res_b['lessee_rsi_multiplier_2036']:.4f}",
            "regime_flipped": "TRUE" if flipped else "FALSE",
        })

    # Single-operator ablation summary across all 81 scenarios
    ablation_configs = {
        "mode_a_uncoupled_000": CouplingDampers(0.0, 0.0, 0.0),
        "only_center5_host_clamp_100": CouplingDampers(1.0, 0.0, 0.0),
        "only_lessee_rsi_escape_010": CouplingDampers(0.0, 1.0, 0.0),
        "only_thermal_seu_tomb_001": CouplingDampers(0.0, 0.0, 1.0),
        "mode_b_full_coupled_111": CouplingDampers(1.0, 1.0, 1.0),
    }
    ablation_summary: Dict[str, Dict[str, object]] = {}
    for name, dmp in ablation_configs.items():
        wins = 0
        central_res = None
        for w_cap, spill, churn, terr_cagr in itertools.product(
            WAGE_CAP_MULTIPLES, SPILLOVER_FACTORS, ANNUAL_CHURN_RATES, TERRESTRIAL_CAGRS
        ):
            r = simulate_trajectory(w_cap, spill, churn, terr_cagr, dmp)
            if r["spacex_wins"]:
                wins += 1
            if (w_cap, spill, churn, terr_cagr) == (4.0, 1.00, 0.20, 0.28):
                central_res = r
        assert central_res is not None
        ablation_summary[name] = {
            "dampers": {
                "host_clamp_alpha": dmp.host_clamp_alpha,
                "lessee_escape_beta": dmp.lessee_escape_beta,
                "thermal_seu_gamma": dmp.thermal_seu_gamma,
            },
            "spacex_wins_out_of_81": wins,
            "central_2036_spacex_gw": central_res["spacex_2036q4_gw"],
            "central_2036_industry_rev_t": central_res["industry_ai_rev_2036_t"],
            "central_2036_spacex_rev_t": central_res["spacex_ai_rev_2036_t"],
        }

    wins_a = sum(1 for s in scenarios if s["mode_a_ark_uncoupled"]["spacex_wins"])
    wins_b = sum(1 for s in scenarios if s["mode_b_center5_coupled"]["spacex_wins"])
    flips = sum(1 for s in scenarios if s["regime_flipped"])
    overtake_hist_a = Counter(
        s["mode_a_ark_uncoupled"]["overtake_year"]
        for s in scenarios
        if s["mode_a_ark_uncoupled"]["overtake_year"] is not None
    )
    central_scen = next(s for s in scenarios if s["scenario_id"] == "S41")

    matrix_payload = {
        "schema_version": "1.0.0",
        "project": "ark-81-coupled-lattice",
        "author": "Jason Yao (Independent Researcher)",
        "horizon": {"start_quarter": "2027Q1", "end_quarter": "2036Q4", "total_quarters": 40},
        "exogenous_grid": {
            "wage_cap_multiple": list(WAGE_CAP_MULTIPLES),
            "spillover_factor": list(SPILLOVER_FACTORS),
            "annual_churn_rate": list(ANNUAL_CHURN_RATES),
            "terrestrial_cagr": list(TERRESTRIAL_CAGRS),
            "total_scenarios": 81,
        },
        "physical_constants": {
            "stefan_boltzmann_sigma_w_m2_k4": STEFAN_BOLTZMANN_SIGMA,
            "radiator_emissivity": RADIATOR_EMISSIVITY,
            "radiator_loop_temp_k": RADIATOR_TEMP_K,
            "orbital_parasitic_flux_w_m2": ORBITAL_IR_ALBEDO_LOAD_WM2,
            "net_double_sided_rejection_w_m2": round(NET_RADIATIVE_FLUX_WM2, 4),
            "required_radiator_km2_per_gw": round(RADIATOR_KM2_PER_GW, 6),
            "training_doubling_multiplier": TRAINING_DOUBLING_MULTIPLIER,
            "lessee_escape_premium_threshold": LEASE_ESCAPE_THRESHOLD,
        },
        "nine_palace_cybernetic_topology": NINE_PALACE_TOPOLOGY,
        "summary": {
            "mode_a_ark_uncoupled_wins": wins_a,
            "mode_b_center5_coupled_wins": wins_b,
            "regime_flipped_scenarios": flips,
            "mode_a_overtake_year_distribution": {str(k): v for k, v in sorted(overtake_hist_a.items())},
            "central_scenario_S41_anchors": {
                "exogenous": central_scen["exogenous"],
                "mode_a": central_scen["mode_a_ark_uncoupled"],
                "mode_b": central_scen["mode_b_center5_coupled"],
            },
        },
        "operator_ablation": ablation_summary,
        "scenarios": scenarios,
    }

    # Write 81_audit_matrix.json
    json_path = out_dir / "81_audit_matrix.json"
    json_path.write_text(json.dumps(matrix_payload, indent=2) + "\n", encoding="utf-8")

    # Write & validate 81_scenario_comparison.tsv
    tsv_path = out_dir / "81_scenario_comparison.tsv"
    _write_and_verify_tsv(tsv_path, tsv_rows, expected_data_rows=81, key_col="scenario_id")

    # Write & validate FALSIFICATION_LEDGER.tsv
    ledger_rows = build_falsification_ledger_rows()
    ledger_path = out_dir / "FALSIFICATION_LEDGER.tsv"
    _write_and_verify_tsv(ledger_path, ledger_rows, expected_data_rows=3, key_col="metric_id")

    return matrix_payload


def _write_and_verify_tsv(
    path: Path, rows: List[Dict[str, object]], expected_data_rows: int, key_col: str
) -> None:
    if len(rows) != expected_data_rows:
        raise ValueError(f"{path.name}: expected {expected_data_rows} rows, got {len(rows)}")
    fieldnames = list(rows[0].keys())
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for r in rows:
            writer.writerow(r)

    # Strict post-write structural verification: exact column alignment, zero empty cells, unique primary keys
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) != expected_data_rows + 1:
        raise RuntimeError(f"{path.name}: line count mismatch ({len(lines)} != {expected_data_rows + 1})")
    expected_cols = len(fieldnames)
    seen_keys = set()
    for line_idx, raw_line in enumerate(lines):
        cols = raw_line.split("\t")
        if len(cols) != expected_cols:
            raise RuntimeError(f"{path.name} line {line_idx + 1}: column count {len(cols)} != {expected_cols}")
        for col_idx, cell in enumerate(cols):
            if cell.strip() == "" or cell.strip().lower() in ("none", "null", "nan"):
                raise RuntimeError(f"{path.name} line {line_idx + 1} col {col_idx + 1}: empty or null value")
        if line_idx > 0:
            pk = cols[0]
            if pk in seen_keys:
                raise RuntimeError(f"{path.name}: duplicate primary key '{pk}' in {key_col}")
            seen_keys.add(pk)


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="81-Scenario ARK vs Center-5 Coupled Lattice Audit Engine")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Output directory for JSON and TSV artifacts (defaults to script directory)",
    )
    args = parser.parse_args(argv)
    payload = run_full_audit(args.out_dir)
    s = payload["summary"]
    c_a = s["central_scenario_S41_anchors"]["mode_a"]
    c_b = s["central_scenario_S41_anchors"]["mode_b"]
    print(
        f"[ARK-QIMEN-AUDIT PASS] Scenarios=81 | "
        f"ModeA_Wins={s['mode_a_ark_uncoupled_wins']}/81 "
        f"(Central 2036: {c_a['spacex_2036q4_gw']:.1f} GW [{c_a['spacex_global_compute_share_2036']*100:.1f}%], "
        f"SpaceX=${c_a['spacex_ai_rev_2036_t']:.2f}T / Industry=${c_a['industry_ai_rev_2036_t']:.2f}T, "
        f"Overtake={c_a['overtake_year']}) | "
        f"ModeB_Wins={s['mode_b_center5_coupled_wins']}/81 "
        f"(Central 2036: {c_b['spacex_2036q4_gw']:.1f} GW [{c_b['spacex_global_compute_share_2036']*100:.1f}%], "
        f"SpaceX=${c_b['spacex_ai_rev_2036_t']:.2f}T / Industry=${c_b['industry_ai_rev_2036_t']:.2f}T) | "
        f"Flipped={s['regime_flipped_scenarios']}/81"
    )
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
