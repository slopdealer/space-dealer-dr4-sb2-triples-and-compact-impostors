# Space Dealer Astronomy Study AS-039: Gaia DR4 SB2 Extremes, Kozai-Pumped Triples, Exact 3D Masses, and Compact-Companion Forensic Audit

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Release Date:** 2026-12-07  
**License:** MIT  
**Paper:** [https://slopdealer.com/research/papers/as-039/](https://slopdealer.com/research/papers/as-039/)

## Overview

This open-data reproducibility archive accompanies Space Dealer Study AS-039, a dual-track all-sky Gaia DR4 investigation pairing **`2,486` high-significance double-lined spectroscopic binaries** (`2,295` `SB2`, `178` `EclipsingSpectroSB2`, `13` `AstroSpectroSB2`; contextualized across all `8,284` all-sky DR4 SB2s) with the **top `2,500` `gaiadr4.vari_compact_companion` candidates** (contextualized across all `6,278` all-sky rows), vetted with live NASA TESS (`SPOC`, `TESS-SPOC`, `QLP`), live IRSA ZTF DR23, NASA HEASARC `eROSITA eRASS1` and multi-mission X-ray catalogs, Gaia DR4 `21"` neighbor cones, and visually verified `30" x 30"` sky cutouts.

### Key Results Archived Here

1. **Exact Resolution of the `gaiadr4.nss_masses` Join-Key Trap:** Composite `(source_id, solution_id)` joins against `gaiadr4.nss_masses` fail silently (`0 / 2,486` and `0 / 8,284`) due to Gaia DPAC's table-level `solution_id` offset (`0x3c1523d0b0874041` vs. `0x3c1523d0b0870021`, `Delta = -16,416`). Joining on `source_id` alone recovers `2,446 / 2,486` (`98.39%`) unique SB2s (`2,557` rows, including `111` multi-entry outer-triple flags), isolating `40 / 2,486` (`1.61%`) genuinely absent and `1 / 13` `AstroSpectroSB2` (`HIP 107731`) omitted from `ASTROSPECTROSB2` masses.
2. **All `3 / 16` Unphysical `P < 1 d, e > 0.1` SB2 Aliases & `2,158 M_sun` Mira Shock Artifact Exposed Live:** Live TESS photometry proves `DR4 6669949215573604736` (`62.1%` W UMa `P/2` fold), `DR4 2299477768899190400` (`1.84%` active binary `P/2` fold), and `DR4 6096836231364558208` (`327 ppm` flat RVS alias), while `DR4 4075820236239643264` (`2,157.9 M_sun`, `156 sigma`) is a `3,577 K` pulsating Mira/LPV with a `0.242"` neighbor.
3. **13 Machine-Precision 3D `AstroSpectroSB2` Dynamical Mass Benchmarks:** Binnendijk Thiele-Innes inversion of paired `OrbitalAlternative` rows matches tabulated inclinations to `max |di| = 1.42e-14 deg` and agrees with `AstroSpectroSB2` within `<= 0.4535 deg`; `20,000`-draw Monte Carlo masses achieve down to `2.33%` precision across `13/13` TESS-verified binaries (`3` newly matched to `eRASS1`).
4. **Brand-New Non-VSX `eRASS1` Eclipsing Twin & Kozai-Pumped Heartbeat Quadruple:** Live TESS S108 SPOC uncovers `35.0%` & `32.2%` eclipses on `32.3 pc` X-ray-saturated K5V twin `HIP 14568` (`DR4 5074604160596736640`, `i = 85.42 deg`, `0.625 + 0.611 M_sun`, `L_X = 4.37e29 erg/s`), while `44` TESS SPOC sectors on `G = 6.93` `HIP 19704` (`DR4 4654325152368529024`, `P = 2.391 d, e = 0.249`, `RUWE = 4.16`, `eRASS1`, plus resolved `8.50"` comoving M-dwarf fourth star) reveal a `+6.56 ppt` (`R^2_14 = 0.959`) periastron tidal heartbeat pulse, joined by convective Kozai triples `TYC 5029-00110-1` (`98.9 sigma` `JerkColour`, `t_circ = 1.56 Gyr`) and `TYC 4595-00505-1` (`RUWE = 21.36`, `t_circ = 0.98 Gyr`).
5. **Deconstruction of `vari_compact_companion`, the `BD+61 487` BH-Impostor Trap, & Sole Isolated Survivor `DR4 5726797280957762560`:** Quantifies `69.3%` (`1,732/2,500`) Gaia DR4 EB and `91.4%` (`128/140`) VSX contamination; documents `BD+61 487` (`DR4 467267432222396544`) as a known MONOS `Oe + O` SB2E multiple (`0.411"` comoving visual partner) masquerading as an X-ray-quiet `2.28 M_sun` SB1 + `14.6%` smooth TESS S86 ellipsoidal; falsifies `DR4 4118039588579443456` in both TESS and ZTF; confirms crowded compact triple `DR4 4093036251889472000` across `827` ZTF epochs; and isolates A0 star `DR4 5726797280957762560` (`14.3%` TESS S99 + `284` ZTF epochs, `0` neighbors in `19"`, `0` X-rays across `5` catalogs).

## Archive Contents

- `tables/gold12_sb2_triples_and_ellipsoidals.csv`: Gold 12 visually and live-TESS verified flagship catalog (Sky Atlas schema, `12/12` non-VSX, `12/12` live TESS, `min pixel_std = 50.88`, `0` overlap with prior published registries or `bh_two_body_orbit`).
- `tables/as039_astrospectrosb2_3d_masses_13.csv`: All 13 exact model-independent 3D dynamical mass benchmarks with Thiele-Innes verification, `nss_masses` comparison, TESS, and HEASARC eRASS1/VSX checks.
- `tables/as039_sb2_enriched_120.csv`: All 120 multiwavelength-enriched SB2 extremes (`23` eRASS1, `56` non-VSX, `8` brand-new non-VSX eRASS1) with Zahn tidal circularization timescales, `a / R_1`, `L_X`, and `log10(L_X / L_bol)`.
- `tables/as039_compact_companion_audit_and_tess.csv`: Complete multi-survey time-domain (TESS + ZTF DR23), X-ray, crowding, and forensic verdict audit for all `12` non-VSX `vari_compact_companion` leads including `BD+61 487`.
- `figures/fig1_sb2_kozai_and_compact_companion_audit.png`: 300-DPI 3-panel SB2 Kozai/tidal wall, pipeline attrition & `nss_masses` trap funnel, and 13-system 3D mass-mass diagram.
- `figures/fig2_live_tess_ellipsoidals_and_sb2_gallery.png`: 300-DPI 6-panel live NASA TESS and ZTF DR23 light-curve gallery (`BD+61 487`, `5726797280957762560`, `HIP 14568`, `HIP 19704`, `HIP 23824`, and `4093036251889472000`).
- `figures/gold12_sb2_ellipsoidal_cutout_sheet.png`: 300-DPI 12-panel `30" x 30"` sky cutout contact sheet (`2MASS-JHK` + `PS1-gri`, `min pixel_std = 50.88`).
- `manifest.json`: SHA-256 cryptographic checksums for all archive deliverables (LF-normalized).
- `verify_as039.py`: Standalone pure-Python-stdlib verification script (16 integrity, scientific, metadata, and hygiene checks).

## Quick Verification

```bash
python verify_as039.py
```

Expected output: `SUMMARY: 16/16 PASS`.
