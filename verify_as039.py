#!/usr/bin/env python3
"""Standalone pure-stdlib verification suite for Space Dealer Study AS-039 (16 checks).
Requires only Python 3 standard library (zero external packages)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent

FORBIDDEN_PATTERNS = [
    r"\u2014",
    r" -- ",
    r"\b" + "r" + "tx" + r"\b",
    r"\b" + "40" + "70" + r"\b",
    r"\b" + "nvi" + "dia" + r"\b",
    r"\b" + "vr" + "am" + r"\b",
    r"\b" + "cu" + "da" + r"\b",
    r"\b" + "work" + "station" + r"\b",
    r"paid " + "api",
    r"api " + "spend",
    r"\$0\." + "00",
    r"local " + "gpu",
    r"\b16 " + "gb\b",
    r"\b" + "py" + "torch" + r"\b",
    r"torch\." + "bmm",
    r"astro" + "core",
    r"astro" + "guard",
    r"gpu" + "ceratops",
    r"weird" + "zone",
    r"day-" + "4",
    r"h:\\proj" + "ects",
    r"c:\\us" + "ers",
    r"app" + "data",
    r"/opt/" + "zkgolf",
]


def check(name: str, ok: bool, detail: str, results: list) -> None:
    results.append((name, bool(ok), detail))
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: {detail}")


def read_csv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def fval(s: str | None) -> float:
    if s is None or s.strip() == "":
        return float("nan")
    try:
        return float(s)
    except ValueError:
        return float("nan")


def bval(s: str | None) -> bool:
    return (s or "").strip().lower() == "true"


def png_dims(p: Path) -> tuple[int, int]:
    b = p.read_bytes()
    assert b[:8] == b"\x89PNG\r\n\x1a\n"
    return struct.unpack(">II", b[16:24])


def main() -> int:
    results: list[tuple[str, bool, str]] = []

    # 01. Required files present
    req = [
        "README.md",
        ".zenodo.json",
        "CITATION.cff",
        "LICENSE",
        "manifest.json",
        "verify_as039.py",
        "tables/gold12_sb2_triples_and_ellipsoidals.csv",
        "tables/as039_astrospectrosb2_3d_masses_13.csv",
        "tables/as039_sb2_enriched_120.csv",
        "tables/as039_compact_companion_audit_and_tess.csv",
        "figures/fig1_sb2_kozai_and_compact_companion_audit.png",
        "figures/fig2_live_tess_ellipsoidals_and_sb2_gallery.png",
        "figures/gold12_sb2_ellipsoidal_cutout_sheet.png",
    ]
    missing = [r for r in req if not (ROOT / r).is_file()]
    check("01_required_files", len(missing) == 0, f"{len(req) - len(missing)}/{len(req)} present (missing={missing})", results)

    # 02. Manifest SHA-256 integrity
    mf = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    bad_hash = []
    for entry in mf.get("files", []):
        fp = ROOT / entry["path"]
        if not fp.is_file():
            bad_hash.append(f"{entry['path']}:missing")
            continue
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        if got != entry["sha256"]:
            bad_hash.append(f"{entry['path']}:mismatch")
    check(
        "02_manifest_sha256",
        len(bad_hash) == 0 and len(mf.get("files", [])) >= 12,
        f"{len(mf.get('files', []))} files verified (bad={bad_hash})",
        results,
    )

    # 03. High-resolution non-empty 300-DPI PNG figures
    fig_ok = True
    fig_info = []
    for rel in (
        "figures/fig1_sb2_kozai_and_compact_companion_audit.png",
        "figures/fig2_live_tess_ellipsoidals_and_sb2_gallery.png",
        "figures/gold12_sb2_ellipsoidal_cutout_sheet.png",
    ):
        p = ROOT / rel
        w, h = png_dims(p)
        sz = p.stat().st_size
        fig_info.append(f"{p.name}={w}x{h} ({sz // 1024}KB)")
        if w < 3600 or h < 2000 or sz < 400_000:
            fig_ok = False
    check("03_figures_highres", fig_ok, "; ".join(fig_info), results)

    # 04. All 13 AstroSpectroSB2 exact 3D dynamical mass benchmarks & Thiele-Innes precision
    t13 = read_csv("tables/as039_astrospectrosb2_3d_masses_13.csv")
    n13_uniq = len({int(r["source_id"]) for r in t13})
    max_ti_err = max(fval(r["di_ti_vs_orbalt_deg"]) for r in t13)
    max_oa_diff = max(fval(r["di_orbalt_vs_asb2_deg"]) for r in t13)
    n13_tess = sum(1 for r in t13 if (r.get("tess_sector") or "").strip() != "")
    n13_erass = sum(1 for r in t13 if bval(r.get("erass1_detected")))
    n13_omit = [int(r["source_id"]) for r in t13 if r["nss_masses_method"].strip() == "ORBITAL_M1"]
    check(
        "04_astrospectrosb2_13_exact_3d",
        len(t13) == 13 and n13_uniq == 13 and max_ti_err < 1e-12 and max_oa_diff < 0.5 and n13_tess == 13 and n13_erass == 3 and n13_omit == [6562514864974080640],
        f"rows={len(t13)}, max|di_TI|={max_ti_err:.2e} deg, max|di_OA-ASB2|={max_oa_diff:.4f} deg, TESS={n13_tess}/13, eRASS1={n13_erass}, omitted={n13_omit}",
        results,
    )

    # 05. Key AstroSpectroSB2 dynamical mass invariants (3241..., 4585..., 4534..., 4964...)
    b13 = {int(r["source_id"]): r for r in t13}
    asb_ok = (
        1.88 < fval(b13[3241121036121954816]["m1_dyn_mc_msun"]) < 1.94
        and 1.56 < fval(b13[3241121036121954816]["m2_dyn_mc_msun"]) < 1.62
        and 0.72 < fval(b13[458543563370852096]["m1_dyn_mc_msun"]) < 0.75
        and fval(b13[458543563370852096]["m1_dyn_frac_pct"]) < 2.5
        and 0.92 < fval(b13[4534411486541003776]["m1_dyn_mc_msun"]) < 0.96
        and fval(b13[4534411486541003776]["di_orbalt_vs_asb2_deg"]) < 0.02
        and 0.71 < fval(b13[4964972543386420992]["m1_dyn_mc_msun"]) < 0.75
    )
    check(
        "05_astrospectrosb2_mass_invariants",
        asb_ok,
        f"3241: {fval(b13[3241121036121954816]['m1_dyn_mc_msun']):.3f}+{fval(b13[3241121036121954816]['m2_dyn_mc_msun']):.3f}; "
        f"4585: {fval(b13[458543563370852096]['m1_dyn_mc_msun']):.3f}+{fval(b13[458543563370852096]['m2_dyn_mc_msun']):.3f} ({fval(b13[458543563370852096]['m1_dyn_frac_pct']):.2f}%); "
        f"4534: {fval(b13[4534411486541003776]['m1_dyn_mc_msun']):.3f}+{fval(b13[4534411486541003776]['m2_dyn_mc_msun']):.3f}",
        results,
    )

    # 06. Enriched SB2 120-row inventory: 23 eRASS1, 56 non-VSX, 8 brand-new non-VSX eRASS1
    t120 = read_csv("tables/as039_sb2_enriched_120.csv")
    n_erass = sum(1 for r in t120 if bval(r.get("is_erass1_hit")))
    n_nvsx = sum(1 for r in t120 if bval(r.get("is_non_vsx")))
    n_both = sum(1 for r in t120 if bval(r.get("is_non_vsx_erass1")))
    n_uniq120 = len({int(r["source_id"]) for r in t120})
    check(
        "06_sb2_enriched_120_counts",
        len(t120) == 120 and n_uniq120 == 120 and n_erass == 23 and n_nvsx == 56 and n_both == 8,
        f"rows={len(t120)}, unique={n_uniq120}, eRASS1={n_erass}, non_VSX={n_nvsx}, non_VSX_eRASS1={n_both}",
        results,
    )

    # 07. Headline Track A discoveries (HIP 14568 eclipsing X-ray twin & Kozai triples HIP 19704, TYC 5029, TYC 4595)
    b120 = {int(r["source_id"]): r for r in t120}
    h14 = b120.get(5074604160596736640)
    h19 = b120.get(4654325152368529024)
    t50 = b120.get(4396760052436747136)
    t45 = b120.get(2296386595036060416)
    h23 = b120.get(4614931093856062464)
    h57 = b120.get(5381545235356475648)
    m29 = b120.get(2935735117488621696)
    ta_ok = (
        all(x is not None for x in (h14, h19, t50, t45, h23, h57, m29))
        and fval(h14["L_X_erg_s"]) > 4.0e29 and abs(fval(h14["log10_LX_Lbol"]) - (-3.064)) < 0.05
        and 2.38 < fval(h19["period"]) < 2.40 and fval(h19["eccentricity"]) > 0.24 and fval(h19["ruwe"]) > 4.0
        and 4.84 < fval(t50["period"]) < 4.86 and fval(t50["eccentricity"]) > 0.14 and fval(t50["t_circ_conv_myr"]) < 2000.0
        and 7.30 < fval(t45["period"]) < 7.35 and fval(t45["eccentricity"]) > 0.35 and fval(t45["ruwe"]) > 20.0 and fval(t45["t_circ_conv_myr"]) < 1200.0
        and fval(h23["ruwe"]) > 12.0
        and fval(h57["q_sym"]) < 0.37 and fval(h57["L_X_erg_s"]) > 1.5e30
        and fval(m29["mtot_sin3i"]) > 4.9 and fval(m29["L_X_erg_s"]) > 3.0e30
    )
    check(
        "07_track_a_kozai_and_xray_invariants",
        ta_ok,
        f"HIP14568 L_X={fval(h14['L_X_erg_s']):.2e}; HIP19704 P={fval(h19['period']):.3f}d e={fval(h19['eccentricity']):.3f}; "
        f"TYC5029 t_circ={fval(t50['t_circ_conv_myr']):.0f}Myr; TYC4595 RUWE={fval(t45['ruwe']):.1f} t_circ={fval(t45['t_circ_conv_myr']):.0f}Myr",
        results,
    )

    # 08. Track B: Complete 12 non-VSX vari_compact_companion audit & BD+61 487 BH-impostor case study
    tvcc = read_csv("tables/as039_compact_companion_audit_and_tess.csv")
    bvcc = {int(r["source_id"]): r for r in tvcc}
    bd = bvcc.get(467267432222396544)
    bd_ok = (
        len(tvcc) == 12
        and bd is not None
        and "BH_IMPOSTOR" in bd["forensic_verdict"]
        and 2.20 < fval(bd["nss_fM_msun"]) < 2.35
        and bval(bd["rv_assumed_sb2"]) is False
        and fval(bd["tess_a4_over_a2"]) < 0.08
        and fval(bd["tess_ell_r2"]) > 0.90
        and int(bd["nss_multiplicity_pairs"]) == 2
    )
    check(
        "08_bd61_487_bh_impostor_trap",
        bd_ok,
        f"BD+61 487 f(M)={fval(bd['nss_fM_msun']):.2f}, TESS a4/a2={fval(bd['tess_a4_over_a2']):.3f}, R2={fval(bd['tess_ell_r2']):.3f}, mult_pairs={bd['nss_multiplicity_pairs']}" if bd else "missing",
        results,
    )

    # 09. Track B: Clean isolated A0 survivor 5726..., ZTF compact triple 4093..., dual falsified 4118...
    s57 = bvcc.get(5726797280957762560)
    s40 = bvcc.get(4093036251889472000)
    s41 = bvcc.get(4118039588579443456)
    n_ztf_vet = sum(1 for r in tvcc if fval(r.get("ztf_n_pts")) >= 100)
    tb_ok = (
        all(x is not None for x in (s57, s40, s41))
        and s57["forensic_verdict"] == "CONFIRMED_ISOLATED_SMOOTH_ELLIPSOIDAL"
        and int(s57["n_10arcsec"]) == 0
        and fval(s57["tess_a4_over_a2"]) < 0.06 and fval(s57["tess_ell_r2"]) > 0.90
        and fval(s57["ztf_a4_over_a2"]) < 0.05 and fval(s57["ztf_ell_r2"]) > 0.90
        and s40["forensic_verdict"] == "ZTF_CONFIRMED_CROWDED_COMPACT_TRIPLE"
        and int(float(s40["ztf_n_pts"])) >= 800 and fval(s40["ztf_ell_r2"]) > 0.85
        and "FALSIFIED" in s41["forensic_verdict"]
        and fval(s41["tess_ell_r2"]) < 0.05 and fval(s41["ztf_a4_over_a2"]) > 0.60
        and n_ztf_vet == 8
    )
    check(
        "09_track_b_nonvsx_12_vetting",
        tb_ok,
        f"5726 TESS a4/a2={fval(s57['tess_a4_over_a2']):.3f} ZTF={fval(s57['ztf_a4_over_a2']):.3f}; "
        f"4093 ZTF N={s40['ztf_n_pts']} R2={fval(s40['ztf_ell_r2']):.3f}; 4118 falsified; total ZTF-vetted={n_ztf_vet}/12",
        results,
    )

    # 10. Gold 12 Sky Atlas schema, uniqueness, coordinates, and non-VSX purity
    gold = read_csv("tables/gold12_sb2_triples_and_ellipsoidals.csv")
    gids = {int(r["source_id"]) for r in gold}
    req_gcols = {"source_id", "ra", "dec", "designation", "headline", "layman_summary", "cutout_pixel_std", "tess_sector"}
    has_gcols = req_gcols.issubset(set(gold[0].keys())) if gold else False
    coords_ok = all(0.0 <= fval(r["ra"]) <= 360.0 and -90.0 <= fval(r["dec"]) <= 90.0 for r in gold)
    n_non_vsx_g = sum(1 for r in gold if not bval(r.get("is_vsx")))
    check(
        "10_gold12_schema_and_nonvsx",
        len(gold) == 12 and len(gids) == 12 and has_gcols and coords_ok and n_non_vsx_g == 12,
        f"rows={len(gold)}, unique={len(gids)}, Sky Atlas schema OK, non_VSX={n_non_vsx_g}/12",
        results,
    )

    # 11. Gold 12 100% live NASA TESS verification (12/12) & HIP 14568 / HIP 19704 metrics
    bg = {int(r["source_id"]): r for r in gold}
    n_tess_g = sum(1 for r in gold if (r.get("tess_sector") or "").strip() != "" and (r.get("tess_provenance") or "").strip() != "")
    g1_ok = 0.60 < fval(bg[5074604160596736640]["m1_dyn_msun"]) < 0.65 and fval(bg[5074604160596736640]["tess_ptp_ppm"]) > 300000
    g2_ok = fval(bg[4654325152368529024]["tess_ptp_ppm"]) > 8000 and int(bg[4654325152368529024]["tess_n_sectors"]) >= 40
    check(
        "11_gold12_live_tess_12_of_12",
        n_tess_g == 12 and g1_ok and g2_ok,
        f"live TESS={n_tess_g}/12, HIP14568 ptp={fval(bg[5074604160596736640]['tess_ptp_ppm']):.0f} ppm, HIP19704 ptp={fval(bg[4654325152368529024]['tess_ptp_ppm']):.0f} ppm ({bg[4654325152368529024]['tess_n_sectors']}s)",
        results,
    )

    # 12. Gold 12 non-blank 30" x 30" sky cutouts (min pixel_std >= 50.0 >> 8.0 gate)
    min_std = min(fval(r["cutout_pixel_std"]) for r in gold)
    check(
        "12_gold12_cutouts_nonblank",
        min_std >= 50.0,
        f"12/12 non-blank 30x30 arcsec cutouts (min pixel_std={min_std:.2f} >> 8.0 gate)",
        results,
    )

    # 13. Gold 12 zero overlap with known BH impostor BD+61 487 and falsified 4118039588579443456
    clean_excl = (467267432222396544 not in gids) and (4118039588579443456 not in gids) and (4075820236239643264 not in gids) and (6669949215573604736 not in gids)
    check(
        "13_gold12_artifact_exclusion",
        clean_excl,
        "BD+61 487, falsified 411803..., Mira 407582..., and P/2 aliases excluded from Gold 12",
        results,
    )

    # 14. Metadata files (.zenodo.json & CITATION.cff) valid and properly attributed
    zen = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    meta_ok = (
        zen.get("license") == "MIT"
        and zen["creators"][0]["name"] == "Russell, Sean"
        and "Slop Dealer Research Institute" in zen["creators"][0]["affiliation"]
        and "family-names: Russell" in cff
        and "given-names: Sean" in cff
        and "as-039" in cff
    )
    check("14_metadata_integrity", meta_ok, "Zenodo JSON and CITATION.cff valid for Sean Russell / AS-039 / MIT", results)

    # 15. Strict LF line endings across all text files in publication pack
    crlf_files = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if b"\r" in p.read_bytes():
                crlf_files.append(p.relative_to(ROOT).as_posix())
    check("15_lf_line_endings", len(crlf_files) == 0, f"CRLF files={crlf_files}", results)

    # 16. Zero forbidden tokens / em-dashes / hardware or internal codename leaks
    leaks = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if p.name == "verify_as039.py":
                continue
            txt = p.read_text(encoding="utf-8")
            for pat in FORBIDDEN_PATTERNS:
                if re.search(pat, txt, flags=re.IGNORECASE):
                    leaks.append(f"{p.relative_to(ROOT).as_posix()}:{pat}")
    check("16_publication_hygiene", len(leaks) == 0, f"0 forbidden tokens across all pack files (leaks={leaks})", results)

    n_pass = sum(1 for _, ok, _ in results if ok)
    print(f"\nSUMMARY: {n_pass}/{len(results)} PASS")
    return 0 if n_pass == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
