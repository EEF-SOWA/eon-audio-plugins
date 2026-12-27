# Pre-Public Readiness Checklist (EON Audio — 20 Repositories)

Owner checklist summarizing concrete licensing, trademark, privacy/hygiene, and technical blockers observed across all 20 EON Audio plugin repositories before full public release or binary distribution.

---

## 1. Licensing & Third-Party Compliance (High Priority)

### 1.1 Missing root `LICENSE` files (13 of 20 repositories)
- [ ] **Rust repos declaring license only in `Cargo.toml` (5 repos)** — add matching root `LICENSE` files:
  - `silk` (`ISC`), `va-pirus` (`ISC`), `console-sum` (`ISC`; note GPLv3 VST3 binaries via `nih-plug`/`vst3-sys`), `multi-fx-rack` (`ISC`; GPLv3 VST3 binaries via `nih-plug`), `chord-voicer` (`GPL-3.0-or-later`).
- [ ] **C++ / JUCE 8 & 9 repos with unresolved license tier (7 repos)** — choose between **AGPLv3** open-source release or a **commercial JUCE license** and commit root `LICENSE` + `THIRD_PARTY_NOTICES.md`:
  - `aoi-yume` (JUCE 8.0.14; `JUCE_DISPLAY_SPLASH_SCREEN` left default), `Tube-comp` (JUCE 9.0.2), `EEC` (JUCE 8.0.9), `YinYeng` (JUCE 8), `EEVE1073-private` (JUCE 9.0.1), `EONisya-private` (JUCE 8.0.14), `Wavetable-private` (JUCE 8.0.14 + vendored `third_party/eon_dsp` headers also lack a license file per `PROVENANCE.md`).
- [ ] **C++ / iPlug2 repo without root `LICENSE` (1 repo)**:
  - `ii76` — finalize and add root `LICENSE` alongside existing `THIRD_PARTY_NOTICES.md`.

### 1.2 Unaligned workspace license (`ai-mastering`)
- [ ] **`ai-mastering` (`Neural Master` / `Neural Track`)**: Root `LICENSE`, `neural_master`, `link/`, and `track/` declare **ISC**, while `dsp/` (`neural_master_dsp`) and `tools/train/` declare **`GPL-3.0-or-later`**. Align all crate licenses (or document intentional GPL-3.0-or-later binary terms consistently).

---

## 2. Trademark & Host-Facing Naming Review (High Priority)

Review hardware/product names appearing in host-visible plug-in names, UI strings, source paths, and docs before public distribution:

- [ ] **`Mini-EEF`** — currently registers in DAW hosts as **`EEF-JP8000`**. Decide whether to rename host-facing product name to `Mini-EEF` (note: check existing session/preset ID compatibility first).
- [ ] **`EONisya-private`** — registers in hosts as **`EON MOTIF6`** and references **`AWM2`** in `Source/UI/PerformPage.h`. Rename host display name and replace placeholder workstation brand strings before going public.
- [ ] **`va-pirus`** — review **`VA Pirus`** naming proximity to trademarked virtual-analog hardware synths.
- [ ] **`eon-audio-god`** — screenshot/source paths reference **`neve1073`** and **`avalon737`** (`Docs/neve1073-ui.png`, `Docs/avalon737-ui.png`, and source directories). Keep/strengthen non-affiliation disclaimer or rename internal paths before publicizing.
- [ ] **`EEVE1073-private`**, **`ii76`**, **`console-sum`**, **`YinYeng`** — review references to third-party hardware/plugin names (`Neve`, `UAD`, `bx`, `1176`, `1073`) in docs and plans (e.g., `ii76/docs/UAD-1176-SOUND-QUALITY-PLAN.md`, `console-sum/docs/validation/2026-11-11-bx-reference/`).

---

## 3. Personal Paths, Emails & Commit History Hygiene (Medium Priority)

Absolute local home paths (`/Users/<user>/...`) appear in tracked docs, test logs, and planning artifacts across **9 repositories** (observed via `git grep`):

| Repository | Tracked files containing `/Users/<user>` | Examples |
| --- | --- | --- |
| `ii76` | 44 files | `docs/UAD-1176-SOUND-QUALITY-PLAN.md`, `quality/*.json` |
| `YinYeng` | 30 files | `docs/plans/*.md`, `docs/sound-quality-review/*/REPORT.md` |
| `Tube-comp` | 19 files | `AGENTS.md`, `CMakeLists.txt`, `docs/evidence/*` |
| `chord-voicer` | 4 files | `data/labels/*.tsv` |
| `EEVE1073-private` | 3 files | `HANDOFF.md`, `docs/EE1073-RESEARCH.md`, `docs/evidence/*` |
| `Wavetable-private` | 3 files | `docs/quality/a0-a1-acceptance.md`, `docs/superpowers/plans/*` |
| `console-sum` | 2 files | `CONTRACT.md`, `docs/2026-11-17-ui-reference-research-and-plan.md` |
| `EEC` | 2 files | `docs/evidence/pluginval-EEC.log`, `docs/evidence/pluginval-EEC_Bus.log` |
| `va-pirus` | 1 file | `docs/research-dsp-gui-2026-11-24.agent.json` |

- [ ] Scrub `/Users/<user>` (and audit personal email addresses in commit history/docs) before making private repos public or cutting public releases.
- [ ] For `Tube-comp/CMakeLists.txt`, verify no hardcoded local path breaks clean clones without `-DJUCE_DIR=`.

---

## 4. Functional, Validation & Release Blockers

### 4.1 Failing automated tests / WIP plugins
- [ ] **`Wavetable-private` (`SEOUL DSP`)**: `ctest` fails 1 of 19 tests — **`InitPatch`** measures **−45.9 LUFS** against its **−18 ± 1 LUFS** target. Fix gain staging or test fixture before release.
- [ ] **`ai-mastering` (`Neural Master` / `Neural Track`)**: Early WIP (0.1.0); **`Neural Track`** has **2 `clap-validator` failures** (32 passed, 2 failed, 10 skipped), and neither plugin has been tested in a DAW or listening session yet.
- [ ] **`EONisya-private` (`EON MOTIF6`)**: Prototype only — LCD text, on-screen keyboard, Song/Pattern tabs, filter-type buttons, element/track grid, and mute/solo are non-functional layout placeholders; MIDI notes are block-quantized.

### 4.2 Pending format validation & DAW verification
- [ ] **`auval` not yet run on latest revision**: `aoi-yume` (cached AU conflict), `EEC`, `EEVE1073-private`, `EONisya-private`, `Wavetable-private`.
- [ ] **Live DAW host & listening tests pending on current revision**: Nearly all repos (except `Fullteq` on Ableton Live 12.4.6 and older revisions of `va-pirus`).
- [ ] **macOS Developer ID Signing & Notarization**: All macOS plugin bundles and installers across the suite are currently **ad-hoc signed (`codesign --sign -`) and unnotarized**, so Gatekeeper will block downloads on other Macs until an Apple Developer ID signing/notarization pipeline is configured.

---

## 5. Per-Repository Readiness Matrix

| Repository | Visibility | Root `LICENSE` | Blocking Items Before Public / Release |
| --- | --- | --- | --- |
| `la-spectrum` | Public | Yes (ISC / VST3 GPLv3) | Signing/notarization for binaries; DAW check |
| `eon-eq` | Public | Yes (MIT) | Signing/notarization for app + HAL driver |
| `Fullteq` | Public | Yes (AGPL-3.0) | Signing/notarization; multi-DAW verification |
| `seedspace` | Public | Yes (GPL-3.0-or-later) | Signing/notarization; DAW check |
| `eon-audio-god` | Public | Yes (GPL-3.0 / JUCE AGPLv3) | Review `neve1073`/`avalon737` paths; DAW check |
| `Mini-EEF` | Public | Yes (GPL-3.0 / JUCE AGPLv3) | Review host name `EEF-JP8000`; DAW check |
| `ai-mastering` | Public | Yes (Unaligned) | Align ISC vs GPL-3.0 crates; fix 2 `Neural Track` CLAP fails; WIP |
| `silk` | Public | **No** (`Cargo.toml`: ISC) | Add root `LICENSE`; DAW check |
| `va-pirus` | Public | **No** (`Cargo.toml`: ISC) | Add root `LICENSE`; review `VA Pirus` name; scrub 1 path |
| `chord-voicer` | Public | **No** (`Cargo.toml`: GPLv3+) | Add root `LICENSE`; scrub 4 label TSV paths; DAW check |
| `console-sum` | Public | **No** (`Cargo.toml`: ISC) | Add root `LICENSE`; scrub 2 paths; re-verify M4L + DAW |
| `multi-fx-rack` | Public | **No** (`Cargo.toml`: ISC) | Add root `LICENSE`; DAW check |
| `aoi-yume` | Public | **No** (JUCE 8 TBD) | Choose JUCE license + add `LICENSE`; run `auval` on installed build |
| `ii76` | Public | **No** (iPlug2 TBD) | Add root `LICENSE`; scrub 44 path refs; review `UAD` doc naming |
| `Tube-comp` | Public | **No** (JUCE 9 TBD) | Choose JUCE license + add `LICENSE`; scrub 19 path refs (incl. `CMakeLists.txt`) |
| `EEC` | Public | **No** (JUCE 8 TBD) | Choose JUCE license + add `LICENSE`; scrub 2 log paths; run `auval` |
| `YinYeng` | Public | **No** (JUCE 8 TBD) | Choose JUCE license + add `LICENSE`; scrub 30 path refs |
| `EEVE1073-private` | Private Prep | **No** (JUCE 9 TBD) | Choose JUCE license + add `LICENSE`; scrub 3 paths; run `auval` |
| `EONisya-private` | Private Prep | **No** (JUCE 8 TBD) | Choose JUCE license + add `LICENSE`; rename `EON MOTIF6`/`AWM2`; prototype UI |
| `Wavetable-private` | Private Prep | **No** (JUCE 8 + `eon_dsp` TBD) | Choose license + `eon_dsp` license; fix `InitPatch` CTest failure; scrub 3 paths |
