<div align="center">

<img src="header.svg" alt="Georgios Kyritsis · Software Engineer | Systems Engineering · Applied ML · Aerospace · Athens, Greece" width="100%" />

[![Website](https://img.shields.io/badge/georgekiritsis.com-111?style=flat-square&logo=googlechrome&logoColor=white)](https://georgekiritsis.com)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0001--4686--2760-111?style=flat-square&logo=orcid&logoColor=A6CE39)](https://orcid.org/0009-0001-4686-2760)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-giorgoskiritsis-111?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/giorgoskiritsis/)
[![Email](https://img.shields.io/badge/Email-georgekiritsis5%40gmail.com-111?style=flat-square&logo=gmail&logoColor=white)](mailto:georgekiritsis5@gmail.com)

<img src="banner.gif" alt="" width="100%" />

</div>

### About

I build systems that turn raw physical data into decisions. My work spans bare-metal flight recorders, real-time 3D engines and ML models that run on operational weather forecasts. I am usually writing C, C++ or Rust, and Python when I need to learn something from the data.

**Research interests:** time-series anomaly detection · ML for weather and physical systems · learning-based perception and autonomy for aerial robotics

### Education

**B.Sc. in Computer Science**, Hellenic Air Force Academy, 2026 · GPA 8.9/10 · **Best Thesis award** of the graduating class (100/100)<br />
<sub>Thesis advisor: Panagiotis Karampelas, Associate Professor</sub>

### Publications

- 📕 &nbsp;**The Use of Artificial Intelligence in Military Simulation Training: Techniques, Applications, and Future Directions**<br />
  <sub>Book chapter · Springer · 2026</sub>
- 📄 &nbsp;**From Raw Telemetry to Mission Debriefing: A 3D Visualization Engine and the End-to-End Pipeline for UAS Search-and-Rescue Training Analysis**<br />
  <sub>Journal · *Simulation Modelling Practice and Theory* (Elsevier) · under review</sub>
- 📄 &nbsp;**Skyris: Deterministic Replay and In-Place Correction for Aircraft Flight-Training Debriefing**<br />
  <sub>Journal · *Journal of Aerospace Information Systems* (AIAA) · under review</sub>

### Research systems

- 🛠 &nbsp;**Ikaros**: flight data recorder on a custom STM32F405 PCB, with bare-metal firmware for Mahony AHRS and Kalman filtering and logging at 100 Hz. [Write-up](https://georgekiritsis.com/writing/ikaros-flight-computer.html)
- 🎮 &nbsp;**Skyris**: C++20 / OpenGL 4.6 engine for deterministic flight replay, with PBR, ECS, adaptive-LOD terrain and Lua scripting. [Write-up](https://georgekiritsis.com/writing/skyris-engine.html)
- 🌲 &nbsp;**Phase-Aware Isolation Forest**: flags pilot-error events separately for each flight phase, benchmarked against LOF and One-Class SVM. [Write-up](https://georgekiritsis.com/writing/phase-aware-anomaly-detection.html)

<sub>Code to be released alongside the publications. More long-form writing at [georgekiritsis.com/writing](https://georgekiritsis.com/writing/).</sub>

### Open source

- 📝 &nbsp;**[Scribe](https://github.com/Scribe-IDE/Scribe)**: offline LaTeX + Python editor that keeps papers reproducible. Notebook figures and measured values, with their uncertainty, flow into the compiled PDF, and only stale notebooks rerun. [scribe.georgekiritsis.com](https://scribe.georgekiritsis.com)<br /><sub>Rust · TypeScript · Tauri 2</sub>
- 🔬 &nbsp;**[glassbox](https://github.com/GeorgeKiritsis/glassbox)**: Claude Code skill that explains a computer science idea by running it. It builds step-through figures where every number comes from the real computation, and proves the model with a check before the page is written. Eleven figures across algorithms, machine learning and computer architecture. [Gallery](https://georgekiritsis.github.io/glassbox/)<br /><sub>JavaScript · Node · Agent Skills</sub>
- 🏛️ &nbsp;**[Living Athens](https://github.com/GeorgeKiritsis/Living-Athens)**: central Athens in 3D, brought to life by live open data. Planes, buses, trolleys, metro and tram move over a miniature of the city, under the real sun, weather and rain. [living-athens.georgekiritsis.com](https://living-athens.georgekiritsis.com/)<br /><sub>TypeScript · three.js · Cloudflare Workers</sub>
- ⚡ &nbsp;**[csv.h](https://github.com/GeorgeKiritsis/Csv.h)**: single-header C99 RFC 4180 CSV library with a zero-allocation streaming core. Differentially tested over ~19M fields and run through 16.3M libFuzzer executions under ASan/UBSan with no errors; 2.6–4.3× faster than libcsv.<br /><sub>C99</sub>
- 📓 &nbsp;**[folio.nvim](https://github.com/GeorgeKiritsis/folio.nvim)**: Jupyter notebooks in Neovim, with cells run on a Jupyter kernel and outputs, LaTeX and plots rendered inline.<br /><sub>Lua · Python</sub>
- 🍎 &nbsp;**[Apple Silicon OpenGL Setup](https://github.com/GeorgeKiritsis/Apple-Silicon-Opengl-Setup-Script)**: one-command OpenGL toolchain (GLFW, GLAD, cglm, sokol) for ARM Macs.<br /><sub>Shell · C</sub>

### Production

- 🌦️ &nbsp;**Official HNMS weather app** (Android · iOS · Web): sole developer across the full stack, from the GRIB-processing backend to the AI-powered map engine and the mobile client.

### Hackathons

- 🧵 &nbsp;**[Thread AI](https://thread-ai-athens.vercel.app/)**, *Apps4Athens 3.0, City of Athens*: readiness planner for life events such as opening a café, moving house or going freelance. It builds an ordered, source-linked action plan from the national Mitos registry of administrative procedures.

### Toolbox

<p align="center">
  <img src="https://skillicons.dev/icons?i=c,cpp,rust,python,ts,pytorch,tensorflow,sklearn,fastapi,nginx,linux,git,latex&perline=13" />
</p>

<p align="center"><sub>My development environment is in <a href="https://github.com/GeorgeKiritsis/Dotfiles"><b>Dotfiles</b></a>, the macOS configuration I work in every day.</sub></p>
