# Public Readiness Checklist (EON Audio — 18 Repositories)

Owner checklist summarizing licensing, naming, privacy/hygiene, and technical items across the 18 EON Audio plugin repositories in the public catalog. All 18 are **public** under [`EEF-SOWA`](https://github.com/EEF-SOWA).

> **Excluded from the public catalog (owner decision):** `EONisya-private` and `EEVE1073-private`. They are not counted or tracked below.
>
> `ableton-cli` is in the catalog as a command-line tool, not a plugin, so it is not counted or tracked below.

---

## 1. Licensing & Third-Party Compliance

The owner chose a free open-source rollout. Assigned licenses:

| License | Repositories |
| --- | --- |
| `AGPL-3.0` | `Fullteq`, `aoi-yume`, `mu-12z`, `EEC`, `YinYeng`, `seoul-dsp` |
| `ISC` | `silk`, `va-pirus`, `neural-track` |
| `ISC (VST3: GPL-3.0)` | `eon-scope`, `sumzero`, `pocket23` |
| `GPL-3.0-or-later` | `chordia`, `seedspace` |
| `GPL-3.0 (JUCE AGPLv3)` | `eon-audio-god`, `Mini-EEF` |
| `MIT` | `eon-eq`, `ii76`, and this catalog (`eon-audio-plugins`) |

- [x] All 18 repositories have a root `LICENSE` matching this table pushed to their default branch (`seoul-dsp` also has `third_party/eon_dsp/LICENSE` (MIT), and all 6 `neural-track` workspace crates are unified under `ISC`).

---

## 2. Product & Hardware Naming (Decided — Not a Blocker)

- [x] Five products and their repositories were rebranded: `multi-fx-rack` → `pocket23` (`Pocket23`), `console-sum` → `sumzero` (`SUMZERO`), `chord-voicer` → `chordia` (`CHORDIA`), `Tube-comp` → `mu-12z` (`MU-12Z`), and `la-spectrum` → `eon-scope` (`EON SCOPE`).
- [x] The owner decided to **keep the other product and hardware names as-is**, including `Mini-EEF` (host name `EEF-JP8000`), `va-pirus`, `eon-audio-god`, `ii76`, and `YinYeng`. No name review is pending.
- [x] Repository/product renames chosen separately by the owner: `Wavetable-private` → `seoul-dsp` (`SEOUL DSP`), and `ai-mastering` → `neural-track` (`Neural Master` → `Neural Track`; companion `Neural Track` → `Neural Track Send`).

---

## 3. Personal Paths, Emails & Commit History Hygiene

- [x] The published default branches of all 18 repositories have **0 tracked files containing absolute macOS home paths** and **0 tracked `.workbuddy-ai` files**.
- [x] `mu-12z/CMakeLists.txt` is portable: it reads `$ENV{JUCE_DIR}` instead of a hardcoded local path.
- [ ] Older commit history still retains past paths unless it is rewritten or squashed later.
- [ ] Audit personal email addresses in commit history.

---

## 4. Functional, Validation & Release Blockers

### 4.1 Automated tests
- [x] **`seoul-dsp` (`SEOUL DSP`)**: clean Universal 2 Release build; **19/19 CTest pass** (`InitPatch` **−17.9 LUFS** against the −18 ± 1 target, `FactoryPreset` 12/12). Per-channel Mod Wheel (CC1), Polyphonic/Channel Aftertouch, CC121 Reset All Controllers, and learned-CC1 suppression are covered. `pluginval` strictness 10 passes on VST3 and AU, `auval -v aumu Hwbl Eona` succeeds, and `CpuBench` 16-voice dense runs at 2.85x realtime.
- [x] **`neural-track` (`Neural Track` / `Neural Track Send`)**: **148 workspace tests pass** (0 failed, 2 ignored); `cargo clippy --workspace --all-targets -- -D warnings` reports 0 warnings. `pluginval` strictness 10 passes on both VST3 plugins, and `clap-validator` passes on both CLAP plugins (34 passed, 0 failed each). The 2 earlier `Neural Track Send` failures are fixed; it now has `Role` and `Send` parameters with instant slot release/re-claim. Still early WIP (0.1.0).

### 4.2 Pending format validation & DAW verification
- [ ] **`auval` not yet run on latest revision**: `aoi-yume` (cached AU conflict), `EEC`.
- [ ] **Live DAW host & listening tests pending on current revision**: Nearly all repos (except `Fullteq` on Ableton Live 12.4.6 and older revisions of `va-pirus`).
- [ ] **macOS Developer ID Signing & Notarization**: All macOS plugin bundles and installers across the suite are currently **ad-hoc signed (`codesign --sign -`) and unnotarized**, so Gatekeeper will block downloads on other Macs until an Apple Developer ID signing/notarization pipeline is configured.

### 4.3 Install guides
- [x] macOS and Windows VST3/AU/CLAP install notes are in place: [`docs/INSTALL-PLUGINS.txt`](docs/INSTALL-PLUGINS.txt), packaged by [`scripts/pack-plugin-zip.sh`](scripts/pack-plugin-zip.sh), plus guides in `Fullteq`, `mu-12z`, and `aoi-yume`.

### 4.4 READMEs & downloads
- [x] All 18 repositories, and this catalog, have a Korean-first `README.md` with an English `README.en.md`.
- [x] All 18 repositories have a GitHub Release with a macOS ZIP, reachable at `https://github.com/EEF-SOWA/<repo>/releases/latest`.
- [x] The 16 cross-platform repositories have a Windows x64 release workflow (`.github/workflows/release-windows.yml`). `eon-eq` and `ii76` are macOS-only.
- [x] Windows x64 ZIPs are verified live on 15 of the 16 cross-platform releases (`Fullteq`, `eon-audio-god`, `mu-12z`, `silk`, `YinYeng`, `sumzero`, `neural-track`, `seedspace`, `pocket23`, `aoi-yume`, `va-pirus`, `Mini-EEF`, `seoul-dsp`, `eon-scope`, `chordia`); `EEC` built cleanly and is re-uploading `EEC-Windows-x64.zip` after a concurrent push/dispatch `--clobber` race.

---

## 5. Per-Repository Readiness Matrix

| Repository | Visibility | License | Remaining Items |
| --- | --- | --- | --- |
| [`eon-scope`](https://github.com/EEF-SOWA/eon-scope) | Public | ISC (VST3: GPL-3.0) | Signing/notarization for binaries; DAW check |
| [`eon-eq`](https://github.com/EEF-SOWA/eon-eq) | Public | MIT | Signing/notarization for app + HAL driver |
| [`Fullteq`](https://github.com/EEF-SOWA/Fullteq) | Public | AGPL-3.0 | Signing/notarization; multi-DAW verification |
| [`seedspace`](https://github.com/EEF-SOWA/seedspace) | Public | GPL-3.0-or-later | Signing/notarization; DAW check |
| [`eon-audio-god`](https://github.com/EEF-SOWA/eon-audio-god) | Public | GPL-3.0 (JUCE AGPLv3) | DAW check |
| [`Mini-EEF`](https://github.com/EEF-SOWA/Mini-EEF) | Public | GPL-3.0 (JUCE AGPLv3) | DAW check |
| [`neural-track`](https://github.com/EEF-SOWA/neural-track) | Public | ISC | DAW + listening tests; WIP |
| [`silk`](https://github.com/EEF-SOWA/silk) | Public | ISC | DAW check |
| [`va-pirus`](https://github.com/EEF-SOWA/va-pirus) | Public | ISC | DAW check |
| [`chordia`](https://github.com/EEF-SOWA/chordia) | Public | GPL-3.0-or-later | DAW check |
| [`sumzero`](https://github.com/EEF-SOWA/sumzero) | Public | ISC (VST3: GPL-3.0) | Re-verify M4L + DAW |
| [`pocket23`](https://github.com/EEF-SOWA/pocket23) | Public | ISC (VST3: GPL-3.0) | DAW check |
| [`aoi-yume`](https://github.com/EEF-SOWA/aoi-yume) | Public | AGPL-3.0 | Run `auval` on installed build |
| [`ii76`](https://github.com/EEF-SOWA/ii76) | Public | MIT | DAW check |
| [`mu-12z`](https://github.com/EEF-SOWA/mu-12z) | Public | AGPL-3.0 | DAW check |
| [`EEC`](https://github.com/EEF-SOWA/EEC) | Public | AGPL-3.0 | Run `auval`; DAW check |
| [`YinYeng`](https://github.com/EEF-SOWA/YinYeng) | Public | AGPL-3.0 | DAW check |
| [`seoul-dsp`](https://github.com/EEF-SOWA/seoul-dsp) | Public | AGPL-3.0 | DAW listening; signing/notarization |
