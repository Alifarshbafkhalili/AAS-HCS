#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# AAS-HCS Core 0.1.1 — Adaptive Agent-based Human Complex Systems
# توسعه داده شده توسط شتاب‌دهنده فرابُعد گستران اطلس — علی فرشباف خلیلی
# Developed by Farab'ad Goshtaran-e Atlas Accelerator — Ali Farshbaf Khalili
# Email: alifarshbafkhalili@gmail.com
# License: AAS-HCS Core Edition License (see LICENSE)
"""AAS-HCS Core 0.1 — command-line runner.

Examples:
    python main_aas_hcs.py                          # 1000 founders, 50 years
    python main_aas_hcs.py --pop 2000 --years 30 --seed 11
    python main_aas_hcs.py --tfr-scale 1.4          # high-fertility scenario
    python main_aas_hcs.py --migration-in 0.01      # with in-migration
    python main_aas_hcs.py --no-leslie --quiet      # skip calibration chart

Outputs land in --outdir (default aas_hcs_output/):
    aas_hcs.sqlite                     full event-sourced database
    census.csv                         every individual ever created
    summary_<run>.json                 statistics + attribution metadata
    aas_hcs_report_<run>.html          self-contained report (charts inside)
    charts/*.png                       individual chart files
"""
from __future__ import annotations

import argparse
import sys

from aas_hcs import (ATTRIBUTION_EN, ATTRIBUTION_FA, CONTACT_LINE,
                     SimConfig, __version__)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="main_aas_hcs.py",
        description="AAS-HCS Core 0.1 — agent-based human complex systems "
                    "simulator (population, lifecycle, genealogy).")
    parser.add_argument("--pop", type=int, default=1000,
                        help="founding population size (default 1000)")
    parser.add_argument("--years", type=int, default=50,
                        help="years to simulate (default 50)")
    parser.add_argument("--seed", type=int, default=7,
                        help="deterministic RNG seed (default 7)")
    parser.add_argument("--tfr-scale", type=float, default=1.0,
                        help="multiplier on the fertility schedule")
    parser.add_argument("--migration-in", type=float, default=0.0,
                        help="annual in-migration rate (fraction of pop)")
    parser.add_argument("--migration-out", type=float, default=0.0,
                        help="annual out-migration rate (fraction of pop)")
    parser.add_argument("--outdir", type=str, default="aas_hcs_output",
                        help="output directory")
    parser.add_argument("--db", type=str, default=None,
                        help="SQLite path (default: <outdir>/aas_hcs.sqlite)")
    parser.add_argument("--preset", type=str, default=None,
                        help="calibrate to real country data (e.g. 'iran' "
                             "— World Bank 2024: TFR 1.684, e0 77.85, "
                             "IMR 10.3/1000); overrides --tfr-scale")
    parser.add_argument("--label", type=str, default="baseline",
                        help="run label recorded in metadata")
    parser.add_argument("--no-leslie", action="store_true",
                        help="skip the Leslie calibration check")
    parser.add_argument("--no-report", action="store_true",
                        help="skip charts/HTML/CSV/JSON outputs")
    parser.add_argument("--quiet", action="store_true",
                        help="suppress progress prints")
    args = parser.parse_args(argv)

    print("=" * 62)
    print(ATTRIBUTION_FA)
    print(ATTRIBUTION_EN)
    print(CONTACT_LINE)
    print(f"AAS-HCS Core {__version__} | AAS-Pro coordination: Phase 3")
    print("=" * 62)

    if args.preset:
        from aas_hcs.presets import preset, preset_documentation
        doc = preset_documentation(args.preset)
        cfg = preset(
            args.preset,
            initial_population=args.pop,
            years=args.years,
            seed=args.seed,
            migration_in_annual=args.migration_in,
            migration_out_annual=args.migration_out,
            run_label=args.label or f"preset_{args.preset}",
        )
        print(f"پریست واقعی فعال شد: {doc['label']}")
        print(f"  TFR {doc['tfr']} | e0 {doc['e0']} | IMR "
              f"{doc['imr_per_1000']}/1000  — منبع: {doc['source']}")
        print(f"  tfr_scale محاسبه‌شده: {doc['tfr_scale_used']:.3f} "
              f"(با ضریب واسطه‌گری ازدواج {doc['mediation_factor']})")
    else:
        cfg = SimConfig(
            initial_population=args.pop,
            years=args.years,
            seed=args.seed,
            tfr_scale=args.tfr_scale,
            migration_in_annual=args.migration_in,
            migration_out_annual=args.migration_out,
            run_label=args.label,
        )
    from aas_hcs.simulation import Simulation
    sim = Simulation(cfg, outdir=args.outdir, db_path=args.db,
                     quiet=args.quiet,
                     with_report=not args.no_report,
                     with_leslie=not args.no_leslie)
    stats = sim.run()

    print("-" * 62)
    print(f"Run ID          : {stats['run_id']}")
    print(f"Seed            : {stats['seed']}   "
          f"Config hash: {stats['config_hash']}")
    print(f"Final alive     : {stats['alive']} "
          f"(M {stats['alive_males']} / F {stats['alive_females']})")
    print(f"Births / Deaths : {stats['total_births']} / {stats['total_deaths']}")
    print(f"Marriages       : {stats['total_marriages']}   "
          f"Divorces: {stats['total_divorces']}")
    print(f"TFR target/real : {stats['tfr_target']} / {stats['tfr_achieved']}")
    print(f"Life expectancy : {stats['life_expectancy_e0']} years")
    print(f"Max generation  : {stats['max_generation']}")
    if getattr(sim, "leslie_comparison", None):
        lc = sim.leslie_comparison
        print(f"Leslie check    : ABM F {lc['final_female_abm']:.0f} vs "
              f"Leslie F {lc['final_female_leslie']:.0f} "
              f"({100 * lc['final_rel_diff']:+.1f}%)")
    if not args.no_report:
        print(f"Report          : {args.outdir}/"
              f"aas_hcs_report_{sim.run_id}.html")
    print("-" * 62)
    print(ATTRIBUTION_FA)
    return 0


if __name__ == "__main__":
    sys.exit(main())
