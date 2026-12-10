<div align="center">


# Georgios Kyritsis

Software Engineer · ML Researcher · Athens, Greece

[![Website](https://img.shields.io/badge/georgekiritsis.com-111?style=flat-square&logo=googlechrome&logoColor=white)](https://georgekiritsis.com)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0001--4686--2760-111?style=flat-square&logo=orcid&logoColor=A6CE39)](https://orcid.org/0009-0001-4686-2760)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-giorgoskiritsis-111?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/giorgoskiritsis/)
[![Email](https://img.shields.io/badge/Email-georgekiritsis5%40gmail.com-111?style=flat-square&logo=gmail&logoColor=white)](mailto:georgekiritsis5@gmail.com)

<img src="banner.png" alt="" width="100%" />

</div>

---

### About

I build systems that turn raw physical data into decisions. My work spans bare-metal flight recorders, real-time 3D engines and ML models that run on operational weather forecasts. I am usually writing C, C++ or Rust, and Python when I need to learn something from the data.

**Research interests:** time-series anomaly detection · ML for weather and physical systems · learning-based perception and autonomy for aerial robotics

### Education

**B.Sc. in Computer Science**, Hellenic Air Force Academy, 2026. GPA 8.9/10. **Best Thesis award** of the graduating class (100/100).

---

### Publications

| | Title | Venue | Status |
|---|---|---|---|
| Chapter | The Use of Artificial Intelligence in Military Simulation Training: Techniques, Applications, and Future Directions | Springer | 2026 |
| Journal | From Raw Telemetry to Mission Debriefing: A 3D Visualization Engine and the End-to-End Pipeline for UAS Search-and-Rescue Training Analysis | *Simulation Modelling Practice and Theory* (Elsevier) | Under review |
| Journal | Skyris: Deterministic Replay and In-Place Correction for Aircraft Flight-Training Debriefing | *Journal of Aerospace Information Systems* (AIAA) | Under review |

### Open source

| Project | What it is | Stack |
|---|---|---|
| [**Scribe**](https://github.com/Scribe-IDE/Scribe) | Offline LaTeX + Python editor that keeps papers reproducible. Notebook figures and measured values, with their uncertainty, flow into the compiled PDF, and only stale notebooks rerun. [scribe.georgekiritsis.com](https://scribe.georgekiritsis.com) | Rust · TypeScript · Tauri 2 |
| [**csv.h**](https://github.com/GeorgeKiritsis/Csv.h) | Single-header C99 RFC 4180 CSV library with a zero-allocation streaming core. Differentially tested over ~19M fields and run through 16.3M libFuzzer executions under ASan/UBSan with no errors. 2.6–4.3× faster than libcsv | C99 |
| [**Apple-Silicon-OpenGL-Setup-Script**](https://github.com/GeorgeKiritsis/Apple-Silicon-Opengl-Setup-Script) | One-command OpenGL toolchain (GLFW, GLAD, cglm, sokol) for ARM Macs | Shell · C |

### Research systems

- **Ikaros:** custom flight data recorder built on an STM32F405 PCB, with bare-metal firmware for Mahony AHRS and Kalman filtering and logging at 100 Hz. [Deep-dive →](https://georgekiritsis.com/writing/ikaros-flight-computer.html)
- **Skyris:** C++20 / OpenGL 4.6 engine for deterministic flight replay, with PBR, ECS, adaptive-LOD terrain and Lua scripting. [Deep-dive →](https://georgekiritsis.com/writing/skyris-engine.html)
- **Phase-Aware Isolation Forest:** flags pilot-error events separately for each flight phase, benchmarked against LOF and One-Class SVM. [Deep-dive →](https://georgekiritsis.com/writing/phase-aware-anomaly-detection.html)

*Code to be released alongside the publications. More long-form writing at [georgekiritsis.com/writing](https://georgekiritsis.com/writing/).*

### Production

- **Official HNMS weather app** (Android · iOS · Web): sole developer across the full stack, from the GRIB-processing backend to the AI-powered map engine and the mobile client.

### Hackathons

- **[Thread AI](https://thread-ai-athens.vercel.app/)** · *Apps4Athens 3.0, City of Athens*: readiness planner for life events such as opening a café, moving house or going freelance. Describe the goal and it builds an ordered, source-linked action plan from the national Mitos registry of administrative procedures, with shared documents, parallelizable steps, and official values kept apart from estimates.

---

### Toolbox

<p>
  <img src="https://skillicons.dev/icons?i=c,cpp,rust,python,ts,pytorch,tensorflow,sklearn,fastapi,nginx,linux,git,latex&perline=13" />
</p>

My development environment is in [**Dotfiles**](https://github.com/GeorgeKiritsis/Dotfiles), the macOS configuration I work in every day.
