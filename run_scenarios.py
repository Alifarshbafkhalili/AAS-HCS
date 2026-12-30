#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# AAS-HCS Core 0.1.1 — Adaptive Agent-based Human Complex Systems
# توسعه داده شده توسط شتاب‌دهنده فرابُعد گستران اطلس — علی فرشباف خلیلی
# Developed by Farab'ad Goshtaran-e Atlas Accelerator — Ali Farshbaf Khalili
# Email: alifarshbafkhalili@gmail.com
# License: AAS-HCS Core Edition License (see LICENSE)
"""AAS-HCS Scenario Lab — compare policy/scenario questions in one report.

Built-in fertility question (what aging does each fertility level produce):

    python run_scenarios.py --pop 1000 --years 50 --seed 7

Custom scenario sets are defined through the Python API (see README):

    from aas_hcs.scenarios import Scenario, ScenarioRunner
    runner = ScenarioRunner([
        Scenario("base",  "خط پایه", {}),
        Scenario("lowf",  "باروری کم", {"tfr_scale": 0.7}),
        Scenario("migin", "مهاجرت ورودی", {"migration_in_annual": 0.01}),
    ], outdir="scenarios_out", pop=1000, years=50, seed=7)
    runner.run_all()

Outputs in --outdir:
    scenario_<name>/        full validated run (sqlite + census.csv + summary)
    charts/cmp_*.png        comparison charts
    comparison.json         machine-readable comparison
    comparison_report.html  self-contained RTL report with attribution
"""
from __future__ import annotations

import argparse
import sys

from aas_hcs import (ATTRIBUTION_EN, ATTRIBUTION_FA, CONTACT_LINE,
                     __version__)
from aas_hcs.scenarios import Scenario, ScenarioRunner


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="run_scenarios.py",
        description="AAS-HCS Scenario Lab — run and compare scenarios.")
    parser.add_argument("--pop", type=int, default=1000)
    parser.add_argument("--years", type=int, default=50)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--low", type=float, default=0.7,
                        help="tfr_scale of the low-fertility scenario")
    parser.add_argument("--high", type=float, default=1.4,
                        help="tfr_scale of the high-fertility scenario")
    parser.add_argument("--outdir", type=str, default="scenarios_out")
    args = parser.parse_args(argv)

    print("=" * 62)
    print(ATTRIBUTION_FA)
    print(ATTRIBUTION_EN)
    print(CONTACT_LINE)
    print(f"AAS-HCS Core {__version__} — Scenario Lab")
    print("=" * 62)
    print(f"question: what does each fertility level do to this society?")
    print(f"  founders={args.pop}  years={args.years}  seed={args.seed} "
          f"(same seed across scenarios)")
    print()

    scenarios = [
        Scenario("baseline", f"خط پایه (TFR×1.0)", {}),
        Scenario("low_fertility", f"باروری کم (TFR×{args.low})",
                 {"tfr_scale": args.low}),
        Scenario("high_fertility", f"باروری بالا (TFR×{args.high})",
                 {"tfr_scale": args.high}),
    ]
    runner = ScenarioRunner(scenarios, outdir=args.outdir,
                            pop=args.pop, years=args.years, seed=args.seed,
                            quiet=False)
    results = runner.run_all()

    print("-" * 62)
    hdr = (f"{'scenario':<22}{'alive':>8}{'%65+':>8}{'%<15':>8}"
           f"{'oldDep':>8}{'TFR':>7}{'meanAge':>9}{'widowed':>9}")
    print(hdr)
    for r in results:
        s, d = r["stats"], r["dependency"]
        print(f"{r['label'][:22]:<22}{s['alive']:>8}"
              f"{d['pct_65_plus']:>8.1f}{d['pct_0_14']:>8.1f}"
              f"{d['old_dependency']:>8.2f}{s['tfr_achieved'] or 0:>7.2f}"
              f"{s['mean_age'] or 0:>9.1f}"
              f"{r['kinship']['widowed_living']:>9}")
    print("-" * 62)
    print(f"comparison report : {args.outdir}/comparison_report.html")
    print(f"comparison data   : {args.outdir}/comparison.json")
    print(ATTRIBUTION_FA)
    return 0


if __name__ == "__main__":
    sys.exit(main())
