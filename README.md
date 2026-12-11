# Gaia DR4 Double-Lined Binaries: A Mass-Table Join Error, Eccentric Short-Period Systems, Gaia-Derived 3D Masses, and Contamination of the Compact-Companion Table (AS-039)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Release Date:** 2026-12-07  
**License:** MIT  
**Paper:** [https://slopdealer.com/research/papers/as-039/](https://slopdealer.com/research/papers/as-039/)

> **Correction notice (9 December 2026).** 2 objects are relabelled after a SIMBAD re-check; prior designations are credited for 5 catalogued objects; 1 cross-reference to earlier studies is added. See the [notice at the end of this file](#correction-notice-9-december-2026) and `tables/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Note (9 December 2026).** Some objects in this study have existing catalogue entries that the text does not mention. See [Further catalogue entries](#further-catalogue-entries-9-december-2026) below.

> **Standard checks notice (9 December 2026).** Notes are added for 2 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `tables/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Light-curve check (10 December 2026).** Gaia DR4 epoch photometry and ZTF light curves favour the binary reading of TIC 307462961 over its catalogue classification as an RRc pulsator. See the [section in this file](#light-curve-check-10-december-2026), `tables/lightcurve_check_20261210.csv` and `figures/lightcurve_check_20261210.png`. Archived versions before 1.2.0 predate this check.

> **Catalogue audit notice (11 December 2026).** 1 object is now listed as an independent recovery, because it was reported earlier by other researchers or already has the same orbit in Gaia DR3. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `tables/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Overview

This open-data reproducibility archive accompanies Space Dealer Study AS-039, a dual-track all-sky Gaia DR4 investigation pairing **`2,486` high-significance double-lined spectroscopic binaries** (`2,295` `SB2`, `178` `EclipsingSpectroSB2`, `13` `AstroSpectroSB2`; contextualized across all `8,284` all-sky DR4 SB2s) with the **top `2,500` `gaiadr4.vari_compact_companion` candidates** (contextualized across all `6,278` all-sky rows), vetted with live NASA TESS (`SPOC`, `TESS-SPOC`, `QLP`), live IRSA ZTF DR23, NASA HEASARC `eROSITA eRASS1` and multi-mission X-ray catalogs, Gaia DR4 `21"` neighbor cones, and visually verified `30" x 30"` sky cutouts.

### Key Results Archived Here

1. **Exact Resolution of the `gaiadr4.nss_masses` Join-Key Trap:** Composite `(source_id, solution_id)` joins against `gaiadr4.nss_masses` fail silently (`0 / 2,486` and `0 / 8,284`) due to Gaia DPAC's table-level `solution_id` offset (`0x3c1523d0b0874041` vs. `0x3c1523d0b0870021`, `Delta = -16,416`). Joining on `source_id` alone recovers `2,446 / 2,486` (`98.39%`) unique SB2s (`2,557` rows, including `111` multi-entry outer-triple flags), isolating `40 / 2,486` (`1.61%`) genuinely absent and `1 / 13` `AstroSpectroSB2` (`HIP 107731`) omitted from `ASTROSPECTROSB2` masses.
2. **All `3 / 16` Unphysical `P < 1 d, e > 0.1` SB2 Aliases & `2,158 M_sun` Mira Shock Artifact Exposed Live:** Live TESS photometry proves `DR4 6669949215573604736` (`62.1%` W UMa `P/2` fold), `DR4 2299477768899190400` (`1.84%` active binary `P/2` fold), and `DR4 6096836231364558208` (`327 ppm` flat RVS alias), while `DR4 4075820236239643264` (`2,157.9 M_sun`, `156 sigma`) is a `3,577 K` pulsating Mira/LPV with a `0.242"` neighbor.
3. **13 Machine-Precision 3D `AstroSpectroSB2` Dynamical Mass Benchmarks:** Binnendijk Thiele-Innes inversion of paired `OrbitalAlternative` rows matches tabulated inclinations to `max |di| = 1.42e-14 deg` and agrees with `AstroSpectroSB2` within `<= 0.4535 deg`; `20,000`-draw Monte Carlo masses achieve down to `2.33%` precision across `13/13` TESS-verified binaries (`3` newly matched to `eRASS1`).
4. **Non-VSX `eRASS1` Eclipsing Twin & Kozai-Pumped Heartbeat Quadruple:** Live TESS S108 SPOC uncovers `35.0%` & `32.2%` eclipses on `32.3 pc` X-ray-saturated K5V twin `HIP 14568` (`DR4 5074604160596736640`, `i = 85.42 deg`, `0.625 + 0.611 M_sun`, `L_X = 4.37e29 erg/s`), while `44` TESS SPOC sectors on `G = 6.93` `HIP 19704` (`DR4 4654325152368529024`, `P = 2.391 d, e = 0.249`, `RUWE = 4.16`, `eRASS1`, plus resolved `8.50"` comoving M-dwarf fourth star) reveal a `+6.56 ppt` (`R^2_14 = 0.959`) periastron tidal heartbeat pulse, joined by convective Kozai triples `TYC 5029-00110-1` (`98.9 sigma` `JerkColour`, `t_circ = 1.56 Gyr`) and `TYC 4595-00505-1` (`RUWE = 21.36`, `t_circ = 0.98 Gyr`).
5. **Deconstruction of `vari_compact_companion`, the `BD+61 487` BH-Impostor Trap, & Candidate Ellipsoidal (Survey-Classified RRc Pulsator) `DR4 5726797280957762560`:** Quantifies `69.3%` (`1,732/2,500`) Gaia DR4 EB and `91.4%` (`128/140`) VSX contamination; documents `BD+61 487` (`DR4 467267432222396544`) as a known MONOS `Oe + O` SB2E multiple (`0.411"` comoving visual partner) masquerading as an X-ray-quiet `2.28 M_sun` SB1 + `14.6%` smooth TESS S86 ellipsoidal; falsifies `DR4 4118039588579443456` in both TESS and ZTF; confirms crowded compact triple `DR4 4093036251889472000` across `827` ZTF epochs; and isolates A0 star `DR4 5726797280957762560` (`14.3%` TESS S99 + `284` ZTF epochs, `0` neighbors in `19"`, `0` X-rays across `5` catalogs).

## Archive Contents

- `tables/gold12_sb2_triples_and_ellipsoidals.csv`: Gold 12 visually and live-TESS verified flagship catalog (Sky Atlas schema, `12/12` non-VSX, `12/12` live TESS, `min pixel_std = 50.88`, `0` overlap with prior published registries or `bh_two_body_orbit`).
- `tables/as039_astrospectrosb2_3d_masses_13.csv`: All 13 exact model-independent 3D dynamical mass benchmarks with Thiele-Innes verification, `nss_masses` comparison, TESS, and HEASARC eRASS1/VSX checks.
- `tables/as039_sb2_enriched_120.csv`: All 120 multiwavelength-enriched SB2 extremes (`23` eRASS1, `56` non-VSX, `8` non-VSX eRASS1) with Zahn tidal circularization timescales, `a / R_1`, `L_X`, and `log10(L_X / L_bol)`.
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

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 7 objects with a specific SIMBAD type or at least five references: **2** are already known in the literature as the same kind of object and are now listed as independent recoveries, not discoveries; **5** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. Objects marked as named in the original text were already identified by a prior designation in this paper; for those, only the catalogue label changes. 1 object presented in this study was also reported in an earlier study of this programme. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `4614931093856062464` | HIP 23824 | HD 35877 | spectroscopic binary | 50 | **Known Object (Independent Recovery).** Already in the literature as young triple-lined hierarchical system HD 35877 (Tokovinin) (SIMBAD: HD 35877, 50 references). This row is an independent recovery, not a new discovery. Named in the original text as HIP 23824. |
| `5381545235356475648` | HIP 57340 | HD 102174 | spectroscopic binary | 12 | **Known Object (Independent Recovery).** Already in the literature as G8III giant spectroscopic binary HD 102174 (SIMBAD: HD 102174, 12 references). This row is an independent recovery, not a new discovery. Named in the original text as HIP 57340. |
| `4654325152368529024` | HIP 19704 | HD 27346 | spectroscopic binary | 39 | Status unchanged. Named in the original text as HIP 19704. |
| `3241121036121954816` | HIP 25073 | HD 35038 | star | 27 | Status unchanged. Named in the original text as HIP 25073. |
| `4964972543386420992` | TYC 7009-00597-1 | CD-38 746 | spectroscopic binary | 6 | Status unchanged. |
| `458543563370852096` | TIC 624876340 | TYC 3694-3624-1 | spectroscopic binary | 3 | Status unchanged. |
| `5726797280957762560` | TIC 307462961 | ATO J124.3501-12.6009 | pulsating variable | 1 | Status unchanged. |

Object also reported in an earlier study of this programme:

- `5726797280957762560`: first reported in AS-016 (https://slopdealer.com/research/papers/as-016/).

## Further catalogue entries (9 December 2026)

The SIMBAD re-check recorded elsewhere in this file searched within 3 arcseconds of the Gaia 2016 position. That radius misses stars with large proper motions, and that re-check did not include the variable-star catalogues. A further check run on the same day found the additional entries below. The check searched SIMBAD at the year-2000 position of each star and matched positions against AAVSO VSX, the ASAS-SN variable star catalogue, the ZTF catalogue of periodic variables (Chen et al. 2020) and the Multiple Star Catalog (Tokovinin 2018).

Where the text above describes one of these objects as uncatalogued, new, absent from VSX or unclassified, this table supersedes that description. The measurements reported in this study are not changed by this section.

| Gaia DR4 source ID | Name used in this study | Existing entry | Catalogue | Listed type | Separation (arcsec) |
|---|---|---|---|---|---|
| `5074604160596736640` | HIP 14568 | V* AE For | SIMBAD | spectroscopic binary; 72 references | 0.00 |
| `5074604160596736640` | HIP 14568 | ASASSN-V J030806.71-244533.0 | ASAS-SN variable stars | ROT: | 4.70 |
| `5726797280957762560` | TIC 307462961 | ASASSN-V J081724.02-123603.4 | ASAS-SN variable stars | RRC; period 0.46814 d | 0.06 |

In particular, `HIP 14568` is the variable star AE For, a binary with 72 references in SIMBAD. Its description in this study as a discovery does not stand; the measurements reported here for it should be read as new data on a known system.

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 2 objects of this study are affected: for **2** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `2296386595036060416` | TYC 4595-00505-1 | Unchanged: Gold Discovery | The wide astrometric orbit (P = 42,147 d) fails the published Gaia reliability cut on orbit-size significance, so the third body needs independent velocities. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (orbit size significance 0.7 against 0.8 needed), so it is a lower-confidence orbit. |
| `5726797280957762560` | TIC 307462961 | Unchanged: Under Review (Known Object) | Survey catalogues classify this star as a pulsating variable (ATLAS, AJ 156, 241, 2018; ASAS-SN as an RRc star with period 0.468 days), which conflicts with an ellipsoidal binary reading. This position is in the Kostov et al. (2025, ApJS 279, 50) list of TESS targets selected by machine learning for possible eclipses; that list is not a catalogue of confirmed eclipsing binaries (corrected 11 December 2026). |

## Light-curve check (10 December 2026)

TIC 307462961 (Gaia DR4 `5726797280957762560`) is listed by ASAS-SN as an RRc pulsator with a period of 0.46814 d, and appears on the Kostov et al. (2025) list of TESS targets selected by machine learning for possible eclipses, which is not a catalogue of confirmed eclipsing binaries. This study read it as an ellipsoidal binary. We tested the two readings with Gaia DR4 epoch photometry in the G, BP and RP bands (71 G epochs, 2014 to 2019) and with ZTF g and r light curves (240 and 284 epochs, 2018 to 2025).

Folded at 0.468142 d, the Gaia light curve splits into two branches with different maxima. Folded at twice that period, 0.936284 d, it forms one curve with two minima of similar depth and two maxima of unequal height, as expected for an ellipsoidal or contact binary.

The colour of the variation separates the two readings. In RR Lyrae stars the brightness change is larger in blue light than in red light, because the temperature of the star changes through the cycle. In ellipsoidal and contact binaries the change is nearly the same in all bands. Measured at one common period, the ratio of the BP to the RP amplitude is 1.04 and the ratio of the ZTF g to the r amplitude is 1.06. The RRc star OGLE-BLG-RRLYR-37250 (study AS-032), measured the same way in Gaia, gives 1.51. The light curves therefore favour the binary reading, at a period of 0.936284 d. The star stays labelled as a known object, because ASAS-SN already catalogues it as a variable star with this light curve.

| quantity | value | note |
| --- | --- | --- |
| Gaia G epochs | 71 | Gaia DR4 epoch photometry |
| ZTF g / r epochs | 240 / 284 | ZTF, flags 0 |
| Lafler-Kinman z at 0.468142 d (Gaia G) | 7.5 | against equal scans around random periods |
| Lafler-Kinman z at 0.936284 d (Gaia G) | 9.3 |  |
| Gaia BP/RP amplitude ratio at 0.936284 d | 1.04 | 6-harmonic fit |
| Gaia BP/RP amplitude ratio at 0.468142 d | 1.01 |  |
| ZTF g/r amplitude ratio at 0.936284 d | 1.06 |  |
| ZTF g/r amplitude ratio at 0.468142 d | 1.02 |  |
| RRc comparison: OGLE-BLG-RRLYR-37250 (AS-032) Gaia BP/RP ratio | 1.51 | at its period 0.300119 d |

Machine-readable copy: `tables/lightcurve_check_20261210.csv`.

![Light-curve check, 10 December 2026](figures/lightcurve_check_20261210.png)

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 1 object is now listed as an independent recovery, because it was reported earlier by other researchers or already has the same orbit in Gaia DR3.

Machine-readable copy: `tables/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `4534411486541003776` | TYC 2112-01695-1 | **Known Object (Independent Recovery)** (was Gold Discovery) | Gaia DR3 already lists an astrometric orbit with the same 219.8 day period (Gaia Collaboration, Arenou et al. 2023). The double-lined orbit and the component masses are reported here. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the NASA TESS mission, with data from the Mikulski Archive for Space Telescopes (MAST); the eROSITA all-sky survey (eRASS1) on the Spectrum-Roentgen-Gamma mission; the Two Micron All Sky Survey; the Zwicky Transient Facility; the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the AAVSO International Variable Star Index (VSX); the Pan-STARRS1 surveys; the All-Sky Automated Survey for Supernovae; the Multiple Star Catalog (Tokovinin). Earlier designations and papers for individual objects are credited in the tables and notes above.
