# EON Audio Plugin Suite

**English** | [한국어](README.ko.md)

Unified catalog of all **22 audio plugins, synthesizers, and utilities** across **20 EON Audio repositories** — built in **Rust** (`nih-plug`, `nice-plug`, `egui`) and **C++20** (`JUCE 8/9`, `iPlug2`).

- **Interactive Web Catalog**: Open [`docs/index.html`](docs/index.html) locally or via GitHub Pages (zero external CDN dependencies, EN / 한국어 toggle, category/format/stack filters, instant search, and lightbox viewer).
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
      <a href="https://github.com/eefsowa-source/Fullteq"><img src="docs/screenshots/fullteq.png" width="420" alt="Fullteq front panel"></a><br>
      <strong><a href="https://github.com/eefsowa-source/Fullteq">Fullteq</a></strong><br>
      <sub>Passive tube program EQ with 5-stage network, triode saturation &amp; hysteresis transformer · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/eon-audio-god"><img src="docs/screenshots/eon-1073-god.png" width="420" alt="EON 1073 GOD panel"></a><br>
      <strong><a href="https://github.com/eefsowa-source/eon-audio-god">EON 1073 GOD</a></strong> <code>eon-audio-god</code><br>
      <sub>Transformer-coupled 3-band console EQ with Jiles-Atherton hysteresis &amp; Koren triode · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/eon-audio-god"><img src="docs/screenshots/eon-737-god.png" width="420" alt="EON 737 GOD panel"></a><br>
      <strong><a href="https://github.com/eefsowa-source/eon-audio-god">EON 737 GOD</a></strong> <code>eon-audio-god</code><br>
      <sub>Class-A 4-band tube EQ with supply sag, thermal drift &amp; 32 kHz air shelf · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/EEVE1073-private"><img src="docs/screenshots/ee-1073.png" height="240" alt="EE-1073 channel strip"></a><br>
      <strong><a href="https://github.com/eefsowa-source/EEVE1073-private">EE-1073</a></strong> <code>EEVE1073-private</code><br>
      <sub>Mic-preamp &amp; 3-band EQ channel strip with 4× polyphase oversampling · VST3 / AU / Standalone · C++20 / JUCE 9</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/eon-eq"><img src="docs/screenshots/eon-eq.png" width="420" alt="EON EQ menu bar editor"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/eon-eq">EON EQ</a></strong><br>
      <sub>macOS 14.2+ menu bar system-wide 8-band PEQ via Core Audio Process Tap / HAL driver · macOS App · Rust / egui</sub>
    </td>
    <td align="center" width="50%"></td>
  </tr>
</table>

### Dynamics & Color

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/ii76"><img src="docs/screenshots/ii76.png" width="420" alt="EE-1176 mkii faceplate"></a><br>
      <strong><a href="https://github.com/eefsowa-source/ii76">EE-1176 mkii</a></strong> <code>ii76</code><br>
      <sub>FET limiting amplifier with two-stage program release, All-Buttons-In &amp; oversampled saturation · VST3 / AU / Standalone · C++20 / iPlug2</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/EEVE1073-private"><img src="docs/screenshots/ee-1176.png" width="420" alt="EE-1176 compressor panel"></a><br>
      <strong><a href="https://github.com/eefsowa-source/EEVE1073-private">EE-1176</a></strong> <code>EEVE1073-private</code><br>
      <sub>Dual-mono FET feedback compressor with ratio-dependent threshold &amp; 4× oversampling · VST3 / AU / Standalone · C++20 / JUCE 9</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/Tube-comp"><img src="docs/screenshots/tube-comp.png" width="420" alt="EON-Vari mu DSP faceplate"></a><br>
      <strong><a href="https://github.com/eefsowa-source/Tube-comp">EON-Vari mu DSP</a></strong> <code>Tube-comp</code><br>
      <sub>Variable-mu tube compressor coupling log-domain dynamics with WDF 12AX7 triode &amp; iron transformer · VST3 / AU / Standalone · C++20 / JUCE 9</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/silk"><img src="docs/screenshots/silk.png" width="420" alt="Silk 3-band harmonic exciter"></a><br>
      <strong><a href="https://github.com/eefsowa-source/silk">Silk</a></strong><br>
      <sub>3-band harmonic exciter with 23 saturation characters, smile curve &amp; air shelf · VST3 / CLAP / Standalone · Rust / nice-plug + egui</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/YinYeng"><img src="docs/screenshots/yinyeng.png" width="420" alt="YinYeng harmonic color panel"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/YinYeng">YinYeng</a></strong><br>
      <sub>Program-dependent odd (YIN) &amp; even (YANG) harmonic residual color processor · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%"></td>
  </tr>
</table>

### Console & Mastering

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/console-sum">
        <img src="docs/screenshots/console-sum-channel.png" height="230" alt="Console Sum Channel mode">
        <img src="docs/screenshots/console-sum-bus.png" height="230" alt="Console Sum Bus mode">
      </a><br>
      <strong><a href="https://github.com/eefsowa-source/console-sum">Console Sum</a></strong> <em>(Channel &amp; Bus)</em><br>
      <sub>Exact encoder/decoder analog console summing with mathematical single-track null · VST3 / Standalone / M4L · Rust / nih-plug + egui</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/EEC">
        <img src="docs/screenshots/eec-channel.png" width="420" alt="EEC Channel strip"><br>
        <img src="docs/screenshots/eec-bus.png" width="420" alt="EEC Bus">
      </a><br>
      <strong><a href="https://github.com/eefsowa-source/EEC">EEC</a></strong> <em>(Channel &amp; Bus)</em><br>
      <sub>Linked multi-instance virtual console summing with shared headroom &amp; strip crosstalk · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/ai-mastering"><img src="docs/screenshots/neural-master.png" width="420" alt="Neural Master editor"></a><br>
      <strong><a href="https://github.com/eefsowa-source/ai-mastering">Neural Master</a></strong> <code>ai-mastering</code><br>
      <sub>On-device AI-assisted mastering plugin (+ companion Neural Track) with reference tone matching &amp; 4× limiter · VST3 / CLAP / Standalone · Rust / nice-plug + egui</sub>
    </td>
    <td align="center" width="50%"></td>
  </tr>
</table>

### Spatial & Multi-FX

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/seedspace"><img src="docs/screenshots/seedspace.png" width="420" alt="Seedspace editor"></a><br>
      <strong><a href="https://github.com/eefsowa-source/seedspace">Seedspace</a></strong><br>
      <sub>Deterministic seed-driven (0–9999) algorithmic reverb, 8-tap echo &amp; pentatonic pitch shimmer · VST3 / CLAP / Standalone · Rust / nih-plug + egui</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/multi-fx-rack"><img src="docs/screenshots/multi-fx-rack.png" width="420" alt="Multi FX Rack 23-slot UI"></a><br>
      <strong><a href="https://github.com/eefsowa-source/multi-fx-rack">Multi FX Rack</a></strong><br>
      <sub>23-slot stereo serial multi-effect in a handheld-console shell with zero-latency 4× saturation block · VST3 / CLAP / Standalone · Rust / nih-plug + egui</sub>
    </td>
  </tr>
</table>

### Synthesizers & Instruments

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/aoi-yume"><img src="docs/screenshots/aoi-yume.png" width="420" alt="Aoi YUME SF2 rompler"></a><br>
      <strong><a href="https://github.com/eefsowa-source/aoi-yume">Aoi YUME</a></strong><br>
      <sub>Polyphonic SoundFont 2 (.sf2) rompler with per-voice drive &amp; 1×–8× oversampled tape/wavefolder bus · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/va-pirus"><img src="docs/screenshots/va-pirus.png" width="420" alt="VA Pirus synth panel"></a><br>
      <strong><a href="https://github.com/eefsowa-source/va-pirus">VA Pirus</a></strong><br>
      <sub>16-voice virtual analog trance synth with 7-saw supersaw, 4-pole ladder filter &amp; onboard FX · VST3 / CLAP · Rust / nice-plug + egui</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/Mini-EEF"><img src="docs/screenshots/mini-eef.png" width="420" alt="Mini-EEF VA synth"></a><br>
      <strong><a href="https://github.com/eefsowa-source/Mini-EEF">Mini-EEF</a></strong><br>
      <sub>4-oscillator polyphonic VA synth with 8-layer unison, multimode filter &amp; 4-slot mod matrix · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/EONisya-private"><img src="docs/screenshots/eonisya.png" width="420" alt="EONisya Perform page"></a><br>
      <strong><a href="https://github.com/eefsowa-source/EONisya-private">EONisya (EON MOTIF6)</a></strong> <code>EONisya-private</code><br>
      <sub>128-voice workstation-style polyphonic synthesizer prototype with 4-oscillator engine &amp; SVF · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/Wavetable-private"><img src="docs/screenshots/seoul-dsp.png" width="420" alt="SEOUL DSP wavetable editor"></a><br>
      <strong><a href="https://github.com/eefsowa-source/Wavetable-private">SEOUL DSP</a></strong> <code>Wavetable-private</code><br>
      <sub>3-oscillator hybrid wavetable synth with drawable 16×2048 frames, 128-voice pool &amp; 90 visual looks · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%"></td>
  </tr>
</table>

### Utility & MIDI

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/la-spectrum"><img src="docs/screenshots/la-spectrum.png" width="420" alt="LA Spectrum analyzer"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/la-spectrum">LA Spectrum</a></strong><br>
      <sub>Zero-latency pass-through 24-band spectrum, LUFS, true-peak &amp; correlation analyzer with UDP telemetry · VST3 · Rust / nih-plug + egui</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/chord-voicer"><img src="docs/screenshots/chord-voicer.png" width="420" alt="Chord Voicer editor"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/chord-voicer">Chord Voicer</a></strong><br>
      <sub>Text-to-voicing chord progression generator with smooth voice leading, piano roll &amp; MIDI export · VST3 / Standalone / Web · Rust / nice-plug + egui</sub>
    </td>
  </tr>
</table>

---

## Full Comparison Matrix

| Plugin | Repository | Category | Formats | Stack | License | Status |
| --- | --- | --- | --- | --- | --- | --- |
| [Fullteq](https://github.com/eefsowa-source/Fullteq) | `Fullteq` | EQ & Tone | VST3, AU, Standalone | C++20 / JUCE 8 | AGPL-3.0 | Public (Beta) |
| [EON 1073 GOD](https://github.com/eefsowa-source/eon-audio-god) | `eon-audio-god` | EQ & Tone | VST3, AU, Standalone | C++20 / JUCE 8 | GPL-3.0 (JUCE AGPLv3) | Public |
| [EON 737 GOD](https://github.com/eefsowa-source/eon-audio-god) | `eon-audio-god` | EQ & Tone | VST3, AU, Standalone | C++20 / JUCE 8 | GPL-3.0 (JUCE AGPLv3) | Public |
| [EE-1073](https://github.com/eefsowa-source/EEVE1073-private) | `EEVE1073-private` | EQ & Tone | VST3, AU, Standalone | C++20 / JUCE 9 | Unlicensed (TBD) | Private Prep |
| [EON EQ](https://github.com/EEF-SOWA/eon-eq) | `eon-eq` | EQ & Tone | macOS App | Rust / egui + eframe | MIT | Public |
| [EE-1176 mkii](https://github.com/eefsowa-source/ii76) | `ii76` | Dynamics & Color | VST3, AU, Standalone | C++20 / iPlug2 | Unlicensed (TBD) | Public |
| [EE-1176](https://github.com/eefsowa-source/EEVE1073-private) | `EEVE1073-private` | Dynamics & Color | VST3, AU, Standalone | C++20 / JUCE 9 | Unlicensed (TBD) | Private Prep |
| [EON-Vari mu DSP](https://github.com/eefsowa-source/Tube-comp) | `Tube-comp` | Dynamics & Color | VST3, AU, Standalone | C++20 / JUCE 9 | Unlicensed (TBD) | Public |
| [Silk](https://github.com/eefsowa-source/silk) | `silk` | Dynamics & Color | VST3, CLAP, Standalone | Rust / nice-plug + egui | ISC (`Cargo.toml` only) | Public |
| [YinYeng](https://github.com/EEF-SOWA/YinYeng) | `YinYeng` | Dynamics & Color | VST3, AU, Standalone | C++20 / JUCE 8 | Unlicensed (TBD) | Public |
| [Console Sum](https://github.com/eefsowa-source/console-sum) | `console-sum` | Console & Mastering | VST3, Standalone, M4L | Rust / nih-plug + egui | ISC (VST3: GPL-3.0) | Public |
| [EEC](https://github.com/eefsowa-source/EEC) | `EEC` | Console & Mastering | VST3, AU, Standalone | C++20 / JUCE 8 | Unlicensed (TBD) | Public |
| [Neural Master](https://github.com/eefsowa-source/ai-mastering) | `ai-mastering` | Console & Mastering | VST3, CLAP, Standalone | Rust / nice-plug + egui | ISC / GPL-3.0 (Unaligned) | Public (WIP) |
| [Seedspace](https://github.com/eefsowa-source/seedspace) | `seedspace` | Spatial & Multi-FX | VST3, CLAP, Standalone | Rust / nih-plug + egui | GPL-3.0-or-later | Public |
| [Multi FX Rack](https://github.com/eefsowa-source/multi-fx-rack) | `multi-fx-rack` | Spatial & Multi-FX | VST3, CLAP, Standalone | Rust / nih-plug + egui | ISC (VST3: GPL-3.0) | Public |
| [Aoi YUME](https://github.com/eefsowa-source/aoi-yume) | `aoi-yume` | Synthesizers & Instruments | VST3, AU, Standalone | C++20 / JUCE 8 | Unlicensed (TBD) | Public |
| [VA Pirus](https://github.com/eefsowa-source/va-pirus) | `va-pirus` | Synthesizers & Instruments | VST3, CLAP | Rust / nice-plug + egui | ISC (`Cargo.toml` only) | Public |
| [Mini-EEF](https://github.com/eefsowa-source/Mini-EEF) | `Mini-EEF` | Synthesizers & Instruments | VST3, AU, Standalone | C++20 / JUCE 8 | GPL-3.0 (JUCE AGPLv3) | Public |
| [EONisya (EON MOTIF6)](https://github.com/eefsowa-source/EONisya-private) | `EONisya-private` | Synthesizers & Instruments | VST3, AU, Standalone | C++20 / JUCE 8 | Unlicensed (TBD) | Private Prep (Prototype) |
| [SEOUL DSP](https://github.com/eefsowa-source/Wavetable-private) | `Wavetable-private` | Synthesizers & Instruments | VST3, AU, Standalone | C++20 / JUCE 8 | Unlicensed (TBD) | Private Prep (Prototype) |
| [LA Spectrum](https://github.com/EEF-SOWA/la-spectrum) | `la-spectrum` | Utility & MIDI | VST3 | Rust / nih-plug + egui | ISC (VST3: GPL-3.0) | Public |
| [Chord Voicer](https://github.com/EEF-SOWA/chord-voicer) | `chord-voicer` | Utility & MIDI | VST3, Standalone, Web | Rust / nice-plug + egui | GPL-3.0-or-later | Public |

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
