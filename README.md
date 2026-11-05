<h1 align="center">Georgios Kiritsis</h1>

<p align="center">
  Aerospace machine learning &nbsp;·&nbsp; real-time systems &nbsp;·&nbsp; operational meteorology
  <br>
  Senior Software Engineer, Hellenic National Meteorological Service &nbsp;·&nbsp; 2nd Lieutenant, Hellenic Air Force
</p>

<p align="center">
  <a href="https://georgekiritsis.com">Website</a> &nbsp;·&nbsp;
  <a href="https://georgekiritsis.com/resources/cv.pdf">CV</a> &nbsp;·&nbsp;
  <a href="https://orcid.org/0009-0001-4686-2760">ORCID</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/giorgoskiritsis/">LinkedIn</a> &nbsp;·&nbsp;
  <a href="mailto:georgekiritsis5@gmail.com">Email</a>
</p>

---

I build systems that turn raw sensor and model data into something a person can act on, and I study how machine learning behaves when the data are non-stationary, scarce, or synthetic.

My undergraduate research at the Hellenic Air Force Academy produced an end-to-end flight-data platform now in use with a training squadron: a custom STM32 flight recorder, a C++/OpenGL replay engine, and phase-aware anomaly detection for pilot debriefing. It received the Best Thesis award of the Class of 2026. I now build the operational systems of the Hellenic National Meteorological Service, from raw ECMWF data to the official national weather app.

### Research interests

- Phase-conditional anomaly detection on non-stationary time series
- Synthetic-to-real transfer when training data are unavoidably simulated
- Multimodal sensor fusion and human-state estimation for aviation
- Embedded and edge ML under real-time constraints
- Reproducible benchmarks and tooling for aerospace ML
- Meteorological and satellite data analytics

### Publications

| | |
|---|---|
| **The Use of Artificial Intelligence in Military Simulation Training: Techniques, Applications, and Future Directions** <br> G. Kiritsis, P. Karampelas &nbsp;·&nbsp; *Springer*, book chapter, 2026 | `in press` |
| **From Raw Telemetry to Mission Debriefing: A 3D Visualization Engine and the End-to-End Pipeline for Drone SAR Training Analysis** <br> G. Kiritsis, F. Vakrakos, D. Lappas, G. Pappas, P. Karampelas &nbsp;·&nbsp; *Simulation Modelling Practice and Theory* | `under review` |
| **Skyris: Deterministic Replay and In-Place Correction for Aircraft Flight-Training Debriefing** <br> G. Kiritsis, P. Karampelas &nbsp;·&nbsp; *IEEE Transactions on Aerospace and Electronic Systems* | `under review` |

### Open source

| Project | |
|---|---|
| **[Scribe](https://github.com/Scribe-IDE/Scribe)** <br> <sub>Rust · TypeScript · Tauri</sub> | An offline LaTeX and Python editor that keeps papers reproducible: notebook figures and measured values, with their uncertainty, flow into the compiled PDF, and only stale notebooks rerun. Cross-platform, about 13 MB, MIT. [scribe.georgekiritsis.com](https://scribe.georgekiritsis.com) |
| **[csv.h](https://github.com/GeorgeKiritsis/Csv.h)** <br> <sub>C99</sub> | Single-header RFC 4180 CSV reader and writer with a zero-allocation, zero-copy streaming core. Verified by 55,000 assertions at six re-feed granularities, csv-spectrum 11/11, differential testing against Python's `csv` and libcsv over ~19M fields, and 16.3M clean libFuzzer runs under ASan and UBSan. 2.6x to 4.3x faster than libcsv. |
| **[Apple Silicon OpenGL Setup](https://github.com/GeorgeKiritsis/Apple-Silicon-Opengl-Setup-Script)** <br> <sub>C · Shell</sub> | One-script setup of GLFW, GLAD, cglm and sokol on ARM Macs, with a starter graphics project. |
| **[Kickstart.gfx](https://github.com/GeorgeKiritsis/Kickstart.gfx)** <br> <sub>C++</sub> | Cross-platform starter for C++ graphics with GLFW, GLAD, ImGui and GLM on Windows, Linux and macOS. |

### Research systems

- **Skyris**: custom C++20/OpenGL engine for deterministic flight replay and debriefing, with an EnTT ECS, PBR, quadtree LOD terrain over SRTM and OpenStreetMap, and inline anomaly scoring at a fraction of a millisecond per frame. [Deep-dive](https://georgekiritsis.com/writing/skyris-engine.html) · code to follow.
- **Ikaros**: flight data recorder for the Tecnam P2002-JF trainer: STM32F405, BMI088, LIS2MDL, BMP280, NEO-6M GPS, bare-metal firmware with Mahony AHRS and 100 Hz logging. [Deep-dive](https://georgekiritsis.com/writing/ikaros-flight-computer.html) · code to follow.
- **Phase-aware Isolation Forest**: per-phase anomaly models for flight telemetry, routed by a lightweight phase classifier. [Deep-dive](https://georgekiritsis.com/writing/phase-aware-anomaly-detection.html) · code to follow.

### Operational systems at HNMS

<sub>In production; not open source.</sub>

- **Official HNMS mobile app** (Android, iOS, web), built solo from server to client: a MapLibre GL map engine with interpolated fields and animated wind, CAP alerts, METAR/TAF/SIGMET, 110 weather stations and EUMETSAT imagery.
- **Forecast backend** on raw ECMWF GRIB, four cycles a day: GRIB-to-NetCDF decoding, a cycle-aware completeness gate with per-variable backfill, and a fail-soft FastAPI service that always serves the newest complete run.
- **Fault monitoring for the radar and lightning detection network**, with a retrieval-augmented assistant that guides non-specialist staff through restoration. Cut external technician calls by about half.

### Writing

Long-form technical deep-dives at [georgekiritsis.com/writing](https://georgekiritsis.com/writing/):

- [Phase-Aware Anomaly Detection on Flight Time Series](https://georgekiritsis.com/writing/phase-aware-anomaly-detection.html): why flight telemetry defeats a single global model.
- [Architecture of Skyris: a Real-Time Flight Replay Engine](https://georgekiritsis.com/writing/skyris-engine.html): ECS, PBR, LOD terrain, and deterministic replay.
- [Designing Ikaros: a Cockpit-Class Flight Data Recorder](https://georgekiritsis.com/writing/ikaros-flight-computer.html): hardware, sensor fusion, and a CSV format designed as an interface contract.

---

<sub>B.Sc. Computer Science, Hellenic Air Force Academy, 2026. Diploma thesis on the Ikaros/Skyris platform, advised by Assoc. Prof. P. Karampelas and Sqd. Ldr. F. Vakrakos; graded 100/100, Best Thesis of Class 2026.</sub>
