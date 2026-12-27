# EON Audio 플러그인 스위트

[English](README.md) | **한국어**

**20개 EON Audio 저장소**에 걸친 **22개 오디오 플러그인·신시사이저·유틸리티** 통합 카탈로그입니다. **Rust**(`nih-plug`, `nice-plug`, `egui`)와 **C++20**(`JUCE 8/9`, `iPlug2`) 기반으로 개발되었습니다.

- **인터랙티브 웹 카탈로그**: [`docs/index.html`](docs/index.html) (외부 CDN 의존성 없음, `file://` 및 GitHub Pages 즉시 실행, EN / 한국어 전환, 카테고리·포맷·스택 필터, 실시간 검색, 라이트박스 상세 보기)
- **기계 판독용 스키마**: [`docs/catalog.json`](docs/catalog.json)
- **공개 전 점검 체크리스트**: [`PUBLIC-READINESS.md`](PUBLIC-READINESS.md)

**카테고리 바로가기:**
[EQ & 톤](#eq--톤) ·
[다이내믹스 & 컬러](#다이내믹스--컬러) ·
[콘솔 & 마스터링](#콘솔--마스터링) ·
[공간계 & 멀티 FX](#공간계--멀티-fx) ·
[신시사이저 & 악기](#신시사이저--악기) ·
[유틸리티 & MIDI](#유틸리티--midi) ·
[전체 비교 표](#전체-비교-표)

---

## 비주얼 갤러리

### EQ & 톤

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/Fullteq"><img src="docs/screenshots/fullteq.png" width="420" alt="Fullteq 프론트 패널"></a><br>
      <strong><a href="https://github.com/eefsowa-source/Fullteq">Fullteq</a></strong><br>
      <sub>5단 패시브 회로망·3극관 새추레이션·히스테리시스 트랜스포머 패시브 튜브 EQ · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/eon-audio-god"><img src="docs/screenshots/eon-1073-god.png" width="420" alt="EON 1073 GOD 패널"></a><br>
      <strong><a href="https://github.com/eefsowa-source/eon-audio-god">EON 1073 GOD</a></strong> <code>eon-audio-god</code><br>
      <sub>Jiles-Atherton 히스테리시스와 Koren 3극관을 결합한 트랜스포머 3밴드 콘솔 EQ · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/eon-audio-god"><img src="docs/screenshots/eon-737-god.png" width="420" alt="EON 737 GOD 패널"></a><br>
      <strong><a href="https://github.com/eefsowa-source/eon-audio-god">EON 737 GOD</a></strong> <code>eon-audio-god</code><br>
      <sub>전원 새그·열 드리프트·32 kHz 에어 셸프를 갖춘 클래스 A 4밴드 튜브 EQ · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/EEVE1073-private"><img src="docs/screenshots/ee-1073.png" height="240" alt="EE-1073 채널 스트립"></a><br>
      <strong><a href="https://github.com/eefsowa-source/EEVE1073-private">EE-1073</a></strong> <code>EEVE1073-private</code><br>
      <sub>4× 폴리페이즈 오버샘플링 기반 마이크 프리앰프 &amp; 3밴드 EQ 채널 스트립 · VST3 / AU / Standalone · C++20 / JUCE 9</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/eon-eq"><img src="docs/screenshots/eon-eq.png" width="420" alt="EON EQ 메뉴 바 에디터"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/eon-eq">EON EQ</a></strong><br>
      <sub>Core Audio Process Tap / HAL 드라이버 기반 macOS 14.2+ 시스템 전역 8밴드 PEQ · macOS App · Rust / egui</sub>
    </td>
    <td align="center" width="50%"></td>
  </tr>
</table>

### 다이내믹스 & 컬러

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/ii76"><img src="docs/screenshots/ii76.png" width="420" alt="EE-1176 mkii 페이스플레이트"></a><br>
      <strong><a href="https://github.com/eefsowa-source/ii76">EE-1176 mkii</a></strong> <code>ii76</code><br>
      <sub>프로그램 연동 2단 릴리스·올-버튼 모드·오버샘플링 배음 새추레이션 FET 리미터 · VST3 / AU / Standalone · C++20 / iPlug2</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/EEVE1073-private"><img src="docs/screenshots/ee-1176.png" width="420" alt="EE-1176 컴프레서 패널"></a><br>
      <strong><a href="https://github.com/eefsowa-source/EEVE1073-private">EE-1176</a></strong> <code>EEVE1073-private</code><br>
      <sub>레이시오 연동 스레숄드·4× 오버샘플링 듀얼 모노 FET 피드백 컴프레서 · VST3 / AU / Standalone · C++20 / JUCE 9</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/Tube-comp"><img src="docs/screenshots/tube-comp.png" width="420" alt="EON-Vari mu DSP 페이스플레이트"></a><br>
      <strong><a href="https://github.com/eefsowa-source/Tube-comp">EON-Vari mu DSP</a></strong> <code>Tube-comp</code><br>
      <sub>로그 도메인 다이내믹스와 WDF 12AX7 3극관·아이언 트랜스포머를 결합한 베리-뮤 튜브 컴프레서 · VST3 / AU / Standalone · C++20 / JUCE 9</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/silk"><img src="docs/screenshots/silk.png" width="420" alt="Silk 3밴드 익사이터"></a><br>
      <strong><a href="https://github.com/eefsowa-source/silk">Silk</a></strong><br>
      <sub>23가지 새추레이션 캐릭터·스마일 커브·에어 셸프를 갖춘 3밴드 하모닉 익사이터 · VST3 / CLAP / Standalone · Rust / nice-plug + egui</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/YinYeng"><img src="docs/screenshots/yinyeng.png" width="420" alt="YinYeng 하모닉 컬러 패널"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/YinYeng">YinYeng</a></strong><br>
      <sub>드라이 신호를 보존하면서 프로그램 연동 홀수(YIN)·짝수(YANG) 배음 잔여분만 더하는 컬러 프로세서 · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%"></td>
  </tr>
</table>

### 콘솔 & 마스터링

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/console-sum">
        <img src="docs/screenshots/console-sum-channel.png" height="230" alt="Console Sum 채널 모드">
        <img src="docs/screenshots/console-sum-bus.png" height="230" alt="Console Sum 버스 모드">
      </a><br>
      <strong><a href="https://github.com/eefsowa-source/console-sum">Console Sum</a></strong> <em>(채널 &amp; 버스)</em><br>
      <sub>단일 트랙은 수학적으로 완전 상쇄되고 멀티트랙 합산 시 아날로그 상호작용이 발생하는 콘솔 서밍 · VST3 / Standalone / M4L · Rust / nih-plug + egui</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/EEC">
        <img src="docs/screenshots/eec-channel.png" width="420" alt="EEC 채널 스트립"><br>
        <img src="docs/screenshots/eec-bus.png" width="420" alt="EEC 버스">
      </a><br>
      <strong><a href="https://github.com/eefsowa-source/EEC">EEC</a></strong> <em>(채널 &amp; 버스)</em><br>
      <sub>가상 콘솔 레지스트리를 공유해 헤드룸과 인접 스트립 블리드가 연동되는 채널/버스 서밍 · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/ai-mastering"><img src="docs/screenshots/neural-master.png" width="420" alt="Neural Master 에디터"></a><br>
      <strong><a href="https://github.com/eefsowa-source/ai-mastering">Neural Master</a></strong> <code>ai-mastering</code><br>
      <sub>레퍼런스 톤 매칭·글루·폭·4× 피크 리미터를 제공하는 온디바이스 AI 보조 마스터링(+ Neural Track) · VST3 / CLAP / Standalone · Rust / nice-plug + egui</sub>
    </td>
    <td align="center" width="50%"></td>
  </tr>
</table>

### 공간계 & 멀티 FX

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/seedspace"><img src="docs/screenshots/seedspace.png" width="420" alt="Seedspace 에디터"></a><br>
      <strong><a href="https://github.com/eefsowa-source/seedspace">Seedspace</a></strong><br>
      <sub>0~9999 시드 기반 결정론적 8탭 에코·알고리즘 리버브·펜타토닉 피치 시머 · VST3 / CLAP / Standalone · Rust / nih-plug + egui</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/multi-fx-rack"><img src="docs/screenshots/multi-fx-rack.png" width="420" alt="Multi FX Rack 23슬롯 UI"></a><br>
      <strong><a href="https://github.com/eefsowa-source/multi-fx-rack">Multi FX Rack</a></strong><br>
      <sub>핸드헬드 콘솔 쉘에 23개 직렬 이펙트와 제로 레이턴시 4× 새추레이션 블록을 담은 멀티 FX · VST3 / CLAP / Standalone · Rust / nih-plug + egui</sub>
    </td>
  </tr>
</table>

### 신시사이저 & 악기

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/aoi-yume"><img src="docs/screenshots/aoi-yume.png" width="420" alt="Aoi YUME SF2 롬플러"></a><br>
      <strong><a href="https://github.com/eefsowa-source/aoi-yume">Aoi YUME</a></strong><br>
      <sub>보이스별 새추레이션과 1×~8× 오버샘플링 테이프/웨이브폴더 버스를 갖춘 폴리포닉 SF2 롬플러 · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/va-pirus"><img src="docs/screenshots/va-pirus.png" width="420" alt="VA Pirus 신스 패널"></a><br>
      <strong><a href="https://github.com/eefsowa-source/va-pirus">VA Pirus</a></strong><br>
      <sub>7-소우 슈퍼소우·새추레이션 4폴 래더 필터·내장 FX 탑재 16보이스 VA 트랜스 신스 · VST3 / CLAP · Rust / nice-plug + egui</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/Mini-EEF"><img src="docs/screenshots/mini-eef.png" width="420" alt="Mini-EEF VA 신스"></a><br>
      <strong><a href="https://github.com/eefsowa-source/Mini-EEF">Mini-EEF</a></strong><br>
      <sub>4오실레이터·8유니슨·멀티모드 필터·4슬롯 모듈레이션 매트릭스를 갖춘 폴리포닉 VA 신스 · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/EONisya-private"><img src="docs/screenshots/eonisya.png" width="420" alt="EONisya Perform 페이지"></a><br>
      <strong><a href="https://github.com/eefsowa-source/EONisya-private">EONisya (EON MOTIF6)</a></strong> <code>EONisya-private</code><br>
      <sub>4오실레이터 엔진과 공진 SVF를 탑재한 128보이스 워크스테이션 스타일 신스 프로토타입 · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/eefsowa-source/Wavetable-private"><img src="docs/screenshots/seoul-dsp.png" width="420" alt="SEOUL DSP 웨이브테이블 에디터"></a><br>
      <strong><a href="https://github.com/eefsowa-source/Wavetable-private">SEOUL DSP</a></strong> <code>Wavetable-private</code><br>
      <sub>직접 그릴 수 있는 16×2048 웨이브테이블·128보이스 풀·90종 에디터 룩을 갖춘 하이브리드 신스 · VST3 / AU / Standalone · C++20 / JUCE 8</sub>
    </td>
    <td align="center" width="50%"></td>
  </tr>
</table>

### 유틸리티 & MIDI

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/la-spectrum"><img src="docs/screenshots/la-spectrum.png" width="420" alt="LA Spectrum 애널라이저"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/la-spectrum">LA Spectrum</a></strong><br>
      <sub>제로 레이턴시 패스스루 24밴드 스펙트럼·LUFS·트루 피크·상관도 애널라이저 &amp; 로컬 UDP 텔레메트리 · VST3 · Rust / nih-plug + egui</sub>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/EEF-SOWA/chord-voicer"><img src="docs/screenshots/chord-voicer.png" width="420" alt="Chord Voicer 에디터"></a><br>
      <strong><a href="https://github.com/EEF-SOWA/chord-voicer">Chord Voicer</a></strong><br>
      <sub>텍스트 코드 차트 기반 보이스 리딩 생성·피아노 롤 편집·MIDI 내보내기 · VST3 / Standalone / Web · Rust / nice-plug + egui</sub>
    </td>
  </tr>
</table>

---

## 전체 비교 표

| 플러그인 | 저장소 | 카테고리 | 포맷 | 스택 | 라이선스 | 상태 |
| --- | --- | --- | --- | --- | --- | --- |
| [Fullteq](https://github.com/eefsowa-source/Fullteq) | `Fullteq` | EQ & 톤 | VST3, AU, Standalone | C++20 / JUCE 8 | AGPL-3.0 | 공개 (Beta) |
| [EON 1073 GOD](https://github.com/eefsowa-source/eon-audio-god) | `eon-audio-god` | EQ & 톤 | VST3, AU, Standalone | C++20 / JUCE 8 | GPL-3.0 (JUCE AGPLv3) | 공개 |
| [EON 737 GOD](https://github.com/eefsowa-source/eon-audio-god) | `eon-audio-god` | EQ & 톤 | VST3, AU, Standalone | C++20 / JUCE 8 | GPL-3.0 (JUCE AGPLv3) | 공개 |
| [EE-1073](https://github.com/eefsowa-source/EEVE1073-private) | `EEVE1073-private` | EQ & 톤 | VST3, AU, Standalone | C++20 / JUCE 9 | 미정 (TBD) | 비공개 준비 중 |
| [EON EQ](https://github.com/EEF-SOWA/eon-eq) | `eon-eq` | EQ & 톤 | macOS App | Rust / egui + eframe | MIT | 공개 |
| [EE-1176 mkii](https://github.com/eefsowa-source/ii76) | `ii76` | 다이내믹스 & 컬러 | VST3, AU, Standalone | C++20 / iPlug2 | 미정 (TBD) | 공개 |
| [EE-1176](https://github.com/eefsowa-source/EEVE1073-private) | `EEVE1073-private` | 다이내믹스 & 컬러 | VST3, AU, Standalone | C++20 / JUCE 9 | 미정 (TBD) | 비공개 준비 중 |
| [EON-Vari mu DSP](https://github.com/eefsowa-source/Tube-comp) | `Tube-comp` | 다이내믹스 & 컬러 | VST3, AU, Standalone | C++20 / JUCE 9 | 미정 (TBD) | 공개 |
| [Silk](https://github.com/eefsowa-source/silk) | `silk` | 다이내믹스 & 컬러 | VST3, CLAP, Standalone | Rust / nice-plug + egui | ISC (`Cargo.toml`만 선언) | 공개 |
| [YinYeng](https://github.com/EEF-SOWA/YinYeng) | `YinYeng` | 다이내믹스 & 컬러 | VST3, AU, Standalone | C++20 / JUCE 8 | 미정 (TBD) | 공개 |
| [Console Sum](https://github.com/eefsowa-source/console-sum) | `console-sum` | 콘솔 & 마스터링 | VST3, Standalone, M4L | Rust / nih-plug + egui | ISC (VST3: GPL-3.0) | 공개 |
| [EEC](https://github.com/eefsowa-source/EEC) | `EEC` | 콘솔 & 마스터링 | VST3, AU, Standalone | C++20 / JUCE 8 | 미정 (TBD) | 공개 |
| [Neural Master](https://github.com/eefsowa-source/ai-mastering) | `ai-mastering` | 콘솔 & 마스터링 | VST3, CLAP, Standalone | Rust / nice-plug + egui | ISC / GPL-3.0 (미정렬) | 공개 (WIP) |
| [Seedspace](https://github.com/eefsowa-source/seedspace) | `seedspace` | 공간계 & 멀티 FX | VST3, CLAP, Standalone | Rust / nih-plug + egui | GPL-3.0-or-later | 공개 |
| [Multi FX Rack](https://github.com/eefsowa-source/multi-fx-rack) | `multi-fx-rack` | 공간계 & 멀티 FX | VST3, CLAP, Standalone | Rust / nih-plug + egui | ISC (VST3: GPL-3.0) | 공개 |
| [Aoi YUME](https://github.com/eefsowa-source/aoi-yume) | `aoi-yume` | 신시사이저 & 악기 | VST3, AU, Standalone | C++20 / JUCE 8 | 미정 (TBD) | 공개 |
| [VA Pirus](https://github.com/eefsowa-source/va-pirus) | `va-pirus` | 신시사이저 & 악기 | VST3, CLAP | Rust / nice-plug + egui | ISC (`Cargo.toml`만 선언) | 공개 |
| [Mini-EEF](https://github.com/eefsowa-source/Mini-EEF) | `Mini-EEF` | 신시사이저 & 악기 | VST3, AU, Standalone | C++20 / JUCE 8 | GPL-3.0 (JUCE AGPLv3) | 공개 |
| [EONisya (EON MOTIF6)](https://github.com/eefsowa-source/EONisya-private) | `EONisya-private` | 신시사이저 & 악기 | VST3, AU, Standalone | C++20 / JUCE 8 | 미정 (TBD) | 비공개 준비 중 (프로토타입) |
| [SEOUL DSP](https://github.com/eefsowa-source/Wavetable-private) | `Wavetable-private` | 신시사이저 & 악기 | VST3, AU, Standalone | C++20 / JUCE 8 | 미정 (TBD) | 비공개 준비 중 (프로토타입) |
| [LA Spectrum](https://github.com/EEF-SOWA/la-spectrum) | `la-spectrum` | 유틸리티 & MIDI | VST3 | Rust / nih-plug + egui | ISC (VST3: GPL-3.0) | 공개 |
| [Chord Voicer](https://github.com/EEF-SOWA/chord-voicer) | `chord-voicer` | 유틸리티 & MIDI | VST3, Standalone, Web | Rust / nice-plug + egui | GPL-3.0-or-later | 공개 |

---

## 로컬 미리보기 & GitHub Pages 배포

### 로컬 미리보기

`docs/index.html`은 외부 CDN 없이 모든 CSS·JS·카탈로그 데이터가 인라인으로 포함되어 있어 `file://`로 바로 열거나 로컬 HTTP 서버로 미리 볼 수 있습니다.

```sh
python3 -m http.server -d docs 8080
# http://localhost:8080 접속
```

### GitHub Pages 배포

1. 이 저장소를 GitHub의 `main` 브랜치에 푸시합니다.
2. 저장소의 **Settings → Pages**로 이동합니다.
3. **Build and deployment**에서 **Deploy from a branch**를 선택합니다.
4. 브랜치를 **`main`**, 폴더를 **`/docs`**로 지정한 뒤 **Save**를 누릅니다.
5. 잠시 후 `docs/index.html`이 GitHub Pages로 자동 배포됩니다.
