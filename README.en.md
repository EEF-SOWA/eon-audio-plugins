# EON Audio Plugin Suite

[한국어](README.md) | **English**

Unified catalog of all **20 audio plugins, synthesizers, and utilities** across **19 EON Audio repositories** — built in **Rust** (`nih-plug`, `nice-plug`, `egui`) and **C++20** (`JUCE 8/9`, `iPlug2`).

- **Interactive Web Catalog**: Open [`docs/index.html`](docs/index.html) locally or via GitHub Pages (zero external CDN dependencies, Korean by default with a 한국어 / EN toggle, category/format/stack filters, instant search, and lightbox viewer).
- **Machine-Readable Schema**: [`docs/catalog.json`](docs/catalog.json)
- **Pre-Public Checklist**: [`PUBLIC-READINESS.md`](PUBLIC-READINESS.md)

**Jump to category:**
[EQ & Tone](#eq--tone) ·
[Dynamics & Color](#dynamics--color) ·
[Console & Mastering](#console--mastering) ·
[Spatial & Multi-FX](#spatial--multi-fx) ·
[Synthesizers & Instruments](#synthesizers--instruments) ·
[Utility & MIDI](#utility--midi) ·
[Full Comparison Matrix](#full-comparison-matrix)

---

## Visual Gallery

### EQ & Tone

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/Fullteq"><img src="docs/screenshots/fullteq.png" width="420" alt="Fullteq front panel"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/Fullteq">Fullteq</a></strong><br>
      <sub>Passive tube program EQ with 5-stage network, triode saturation &amp; hysteresis transformer · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/eon-audio-god"><img src="docs/screenshots/eon-1073-god.png" width="420" alt="EON 1073 GOD panel"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/eon-audio-god">EON 1073 GOD</a></strong> <code>eon-audio-god</code><br>
      <sub>Transformer-coupled 3-band console EQ with Jiles-Atherton hysteresis &amp; Koren triode · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/eon-audio-god"><img src="docs/screenshots/eon-737-god.png" width="420" alt="EON 737 GOD panel"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/eon-audio-god">EON 737 GOD</a></strong> <code>eon-audio-god</code><br>
      <sub>Class-A 4-band tube EQ with supply sag, thermal drift &amp; 32 kHz air shelf · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/eon-eq"><img src="docs/screenshots/eon-eq.png" width="420" alt="EON EQ menu bar editor"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/eon-eq">EON EQ</a></strong><br>
      <sub>macOS 14.2+ menu bar system-wide 8-band PEQ via Core Audio Process Tap / HAL driver · macOS App · Rust / egui</sub>
    </td>
  </tr>
</table>

### Dynamics & Color

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/ii76"><img src="docs/screenshots/ii76.png" width="420" alt="EE-1176 mkii faceplate"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/ii76">EE-1176 mkii</a></strong> <code>ii76</code><br>
      <sub>FET limiting amplifier with two-stage program release, All-Buttons-In &amp; oversampled saturation · VST3 / AU / Standalone · C++20 / iPlug2</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/mu-12z"><img src="docs/screenshots/mu-12z.png" width="420" alt="MU-12Z faceplate"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/mu-12z">MU-12Z</a></strong> <code>mu-12z</code><br>
      <sub>Variable-mu tube compressor coupling log-domain dynamics with WDF 12AX7 triode &amp; iron transformer · VST3 / AU / Standalone · C++20 / JUCE 9</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/silk"><img src="docs/screenshots/silk.png" width="420" alt="Silk 3-band harmonic exciter"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/silk">Silk</a></strong><br>
      <sub>3-band harmonic exciter with 23 saturation characters, smile curve &amp; air shelf · VST3 / CLAP / Standalone · Rust / nice-plug + egui</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/YinYeng"><img src="docs/screenshots/yinyeng.png" width="420" alt="YinYeng harmonic color panel"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/YinYeng">YinYeng</a></strong><br>
      <sub>Program-dependent odd (YIN) &amp; even (YANG) harmonic residual color processor · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
  </tr>
</table>

### Console & Mastering

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/sumzero">
        <img src="docs/screenshots/sumzero-channel.png" height="230" alt="SUMZERO Channel mode">
        <img src="docs/screenshots/sumzero-bus.png" height="230" alt="SUMZERO Bus mode">
      </a><br>
      <strong><a href="https://github.com/EEF-SOWA/sumzero">SUMZERO</a></strong> <em>(Channel &amp; Bus)</em><br>
      <sub>Exact encoder/decoder analog console summing with mathematical single-track null · VST3 / Standalone / M4L · Rust / nih-plug + egui</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/EEC">
        <img src="docs/screenshots/eec-channel.png" width="420" alt="EEC Channel strip"><br>
        <img src="docs/screenshots/eec-bus.png" width="420" alt="EEC Bus">
      </a><br>
      <strong><a href="https://github.com/EEF-SOWA/EEC">EEC</a></strong> <em>(Channel &amp; Bus)</em><br>
      <sub>Linked multi-instance virtual console summing with shared headroom &amp; strip crosstalk · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/neural-track"><img src="docs/screenshots/neural-track.png" width="420" alt="Neural Track editor"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/neural-track">Neural Track</a></strong> <code>neural-track</code><br>
      <sub>On-device AI-assisted mastering plugin (+ companion Neural Track Send) with reference tone matching &amp; 4× limiter · VST3 / CLAP / Standalone · Rust / nice-plug + egui</sub>
    </td>
    <td align="center" width="50%"></td>
  </tr>
</table>

### Spatial & Multi-FX

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/seedspace"><img src="docs/screenshots/seedspace.png" width="420" alt="Seedspace editor"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/seedspace">Seedspace</a></strong><br>
      <sub>Deterministic seed-driven (0–9999) algorithmic reverb, 8-tap echo &amp; pentatonic pitch shimmer · VST3 / CLAP / Standalone · Rust / nih-plug + egui</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/pocket23"><img src="docs/screenshots/pocket23.png" width="420" alt="Pocket23 23-slot UI"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/pocket23">Pocket23</a></strong><br>
      <sub>23-slot stereo serial multi-effect in a handheld-console shell with zero-latency 4× saturation block · VST3 / CLAP / Standalone · Rust / nih-plug + egui</sub>
    </td>
  </tr>
</table>

### Synthesizers & Instruments

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/aoi-yume"><img src="docs/screenshots/aoi-yume.png" width="420" alt="Aoi YUME SF2 rompler"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/aoi-yume">Aoi YUME</a></strong><br>
      <sub>Polyphonic SoundFont 2 (.sf2) rompler with per-voice drive &amp; 1×–8× oversampled tape/wavefolder bus · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/va-pirus"><img src="docs/screenshots/va-pirus.png" width="420" alt="VA Pirus synth panel"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/va-pirus">VA Pirus</a></strong><br>
      <sub>16-voice virtual analog trance synth with 7-saw supersaw, 4-pole ladder filter &amp; onboard FX · VST3 / CLAP · Rust / nice-plug + egui</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/Mini-EEF"><img src="docs/screenshots/mini-eef.png" width="420" alt="Mini-EEF VA synth"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/Mini-EEF">Mini-EEF</a></strong><br>
      <sub>4-oscillator polyphonic VA synth with 8-layer unison, multimode filter &amp; 4-slot mod matrix · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/seoul-dsp"><img src="docs/screenshots/seoul-dsp.png" width="420" alt="SEOUL DSP wavetable editor"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/seoul-dsp">SEOUL DSP</a></strong> <code>seoul-dsp</code><br>
      <sub>3-oscillator hybrid wavetable synth with drawable 16×2048 frames, 128-voice pool &amp; 90 visual looks · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
  </tr>
</table>

### Utility & MIDI

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/eon-scope"><img src="docs/screenshots/eon-scope.png" width="420" alt="EON SCOPE analyzer"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/eon-scope">EON SCOPE</a></strong><br>
      <sub>Zero-latency pass-through 24-band spectrum, LUFS, true-peak &amp; correlation analyzer with UDP telemetry · VST3 · Rust / nih-plug + egui</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/chordia"><img src="docs/screenshots/chordia.png" width="420" alt="CHORDIA editor"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/chordia">CHORDIA</a></strong><br>
      <sub>Text-to-voicing chord progression generator with smooth voice leading, piano roll &amp; MIDI export · VST3 / Standalone / Web · Rust / nice-plug + egui</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/ableton-cli"><img src="docs/screenshots/ableton-cli.png" width="420" alt="ableton-cli command list"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/ableton-cli">ableton-cli</a></strong><br>
      <sub>Command-line and MCP control for Ableton Live 12, with stable JSON output for scripts and AI agents · CLI · Rust + Python Remote Script</sub>
    </td>
    <td align="center" width="50%"></td>
  </tr>
</table>

---

## Full Comparison Matrix

| Plugin | Repository | Category | Formats | Stack | License | Status | Download |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Fullteq](https://github.com/EEF-SOWA/Fullteq) | `Fullteq` | EQ & Tone | VST3, AU, Standalone | C++20 / JUCE 8 | AGPL-3.0 | Public (Beta) | [Download](https://github.com/EEF-SOWA/Fullteq/releases/latest) |
| [EON 1073 GOD](https://github.com/EEF-SOWA/eon-audio-god) | `eon-audio-god` | EQ & Tone | VST3, AU, Standalone | C++20 / JUCE 8 | GPL-3.0 (JUCE AGPLv3) | Public | [Download](https://github.com/EEF-SOWA/eon-audio-god/releases/latest) |
| [EON 737 GOD](https://github.com/EEF-SOWA/eon-audio-god) | `eon-audio-god` | EQ & Tone | VST3, AU, Standalone | C++20 / JUCE 8 | GPL-3.0 (JUCE AGPLv3) | Public | [Download](https://github.com/EEF-SOWA/eon-audio-god/releases/latest) |
| [EON EQ](https://github.com/EEF-SOWA/eon-eq) | `eon-eq` | EQ & Tone | macOS App | Rust / egui + eframe | MIT | Public | [Download](https://github.com/EEF-SOWA/eon-eq/releases/latest) |
| [EE-1176 mkii](https://github.com/EEF-SOWA/ii76) | `ii76` | Dynamics & Color | VST3, AU, Standalone | C++20 / iPlug2 | MIT | Public | [Download](https://github.com/EEF-SOWA/ii76/releases/latest) |
| [MU-12Z](https://github.com/EEF-SOWA/mu-12z) | `mu-12z` | Dynamics & Color | VST3, AU, Standalone | C++20 / JUCE 9 | AGPL-3.0 | Public | [Download](https://github.com/EEF-SOWA/mu-12z/releases/latest) |
| [Silk](https://github.com/EEF-SOWA/silk) | `silk` | Dynamics & Color | VST3, CLAP, Standalone | Rust / nice-plug + egui | ISC | Public | [Download](https://github.com/EEF-SOWA/silk/releases/latest) |
| [YinYeng](https://github.com/EEF-SOWA/YinYeng) | `YinYeng` | Dynamics & Color | VST3, AU, Standalone | C++20 / JUCE 8 | AGPL-3.0 | Public | [Download](https://github.com/EEF-SOWA/YinYeng/releases/latest) |
| [SUMZERO](https://github.com/EEF-SOWA/sumzero) | `sumzero` | Console & Mastering | VST3, Standalone, M4L | Rust / nih-plug + egui | ISC (VST3: GPL-3.0) | Public | [Download](https://github.com/EEF-SOWA/sumzero/releases/latest) |
| [EEC](https://github.com/EEF-SOWA/EEC) | `EEC` | Console & Mastering | VST3, AU, Standalone | C++20 / JUCE 8 | AGPL-3.0 | Public | [Download](https://github.com/EEF-SOWA/EEC/releases/latest) |
| [Neural Track](https://github.com/EEF-SOWA/neural-track) | `neural-track` | Console & Mastering | VST3, CLAP, Standalone | Rust / nice-plug + egui | ISC | Public (WIP) | [Download](https://github.com/EEF-SOWA/neural-track/releases/latest) |
| [Seedspace](https://github.com/EEF-SOWA/seedspace) | `seedspace` | Spatial & Multi-FX | VST3, CLAP, Standalone | Rust / nih-plug + egui | GPL-3.0-or-later | Public | [Download](https://github.com/EEF-SOWA/seedspace/releases/latest) |
| [Pocket23](https://github.com/EEF-SOWA/pocket23) | `pocket23` | Spatial & Multi-FX | VST3, CLAP, Standalone | Rust / nih-plug + egui | ISC (VST3: GPL-3.0) | Public | [Download](https://github.com/EEF-SOWA/pocket23/releases/latest) |
| [Aoi YUME](https://github.com/EEF-SOWA/aoi-yume) | `aoi-yume` | Synthesizers & Instruments | VST3, AU, Standalone | C++20 / JUCE 8 | AGPL-3.0 | Public | [Download](https://github.com/EEF-SOWA/aoi-yume/releases/latest) |
| [VA Pirus](https://github.com/EEF-SOWA/va-pirus) | `va-pirus` | Synthesizers & Instruments | VST3, CLAP | Rust / nice-plug + egui | ISC | Public | [Download](https://github.com/EEF-SOWA/va-pirus/releases/latest) |
| [Mini-EEF](https://github.com/EEF-SOWA/Mini-EEF) | `Mini-EEF` | Synthesizers & Instruments | VST3, AU, Standalone | C++20 / JUCE 8 | GPL-3.0 (JUCE AGPLv3) | Public | [Download](https://github.com/EEF-SOWA/Mini-EEF/releases/latest) |
| [SEOUL DSP](https://github.com/EEF-SOWA/seoul-dsp) | `seoul-dsp` | Synthesizers & Instruments | VST3, AU, Standalone | C++20 / JUCE 8 | AGPL-3.0 | Public | [Download](https://github.com/EEF-SOWA/seoul-dsp/releases/latest) |
| [EON SCOPE](https://github.com/EEF-SOWA/eon-scope) | `eon-scope` | Utility & MIDI | VST3 | Rust / nih-plug + egui | ISC (VST3: GPL-3.0) | Public | [Download](https://github.com/EEF-SOWA/eon-scope/releases/latest) |
| [CHORDIA](https://github.com/EEF-SOWA/chordia) | `chordia` | Utility & MIDI | VST3, Standalone, Web | Rust / nice-plug + egui | GPL-3.0-or-later | Public | [Download](https://github.com/EEF-SOWA/chordia/releases/latest) |
| [ableton-cli](https://github.com/EEF-SOWA/ableton-cli) | `ableton-cli` | Utility & MIDI | CLI | Rust + Python Remote Script | MIT | Public | [Download](https://github.com/EEF-SOWA/ableton-cli/releases/latest) |

---

## Preview Locally & Publish via GitHub Pages

### Local preview

`docs/index.html` is completely self-contained (inline CSS, JS, and catalog data, zero external CDNs), so you can either open it directly via `file://` or serve it locally:

```sh
python3 -m http.server -d docs 8080
# Open http://localhost:8080
```

### Publish on GitHub Pages

1. Push this repository to GitHub on the `main` branch.
2. Open **Settings → Pages**.
3. Under **Build and deployment**, select **Deploy from a branch**.
4. Choose branch **`main`** and folder **`/docs`**, then click **Save**.
5. GitHub Pages will publish the interactive catalog directly from `docs/index.html`.

---

## License

This catalog repository is released under the [MIT License](LICENSE). Each plugin repository carries its own license, listed in the [matrix above](#full-comparison-matrix).
