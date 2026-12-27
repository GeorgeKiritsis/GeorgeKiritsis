<div align="center">

<img src="header.svg" alt="Georgios Kyritsis · Software Engineer | Systems Engineering · Applied ML · Aerospace · Athens, Greece" width="100%" />

<a href="https://georgekiritsis.com"><img src="chip-web.svg" alt="Website: georgekiritsis.com" /></a>
<a href="https://orcid.org/0009-0001-4686-2760"><img src="chip-orcid.svg" alt="ORCID: 0009-0001-4686-2760" /></a>
<a href="https://www.linkedin.com/in/giorgoskiritsis/"><img src="chip-linkedin.svg" alt="LinkedIn: giorgoskiritsis" /></a>
<a href="mailto:georgekiritsis5@gmail.com"><img src="chip-email.svg" alt="Email: georgekiritsis5@gmail.com" /></a>

<p>
  <a href="#about"><b>About</b></a> ·
  <a href="#education"><b>Education</b></a> ·
  <a href="#publications"><b>Publications</b></a> ·
  <a href="#research"><b>Research</b></a> ·
  <a href="#open-source"><b>Open source</b></a> ·
  <a href="#coursework"><b>Coursework</b></a> ·
  <a href="#production"><b>Production</b></a> ·
  <a href="#hackathons"><b>Hackathons</b></a> ·
  <a href="#toolbox"><b>Toolbox</b></a>
</p>

</div>

### ~/about

My work spans bare-metal flight recorders, real-time 3D engines and ML models that run on operational weather forecasts.

**Research interests:** time-series anomaly detection · ML for weather and physical systems · learning-based perception and autonomy for aerial robotics

### ~/education

**B.Sc. in Computer Science**, Hellenic Air Force Academy, 2026 · GPA 8.9/10 · **Best Thesis award** of the graduating class (100/100)<br />
<sub>Thesis advisor: Panagiotis Karampelas, Associate Professor</sub>

### ~/publications

- 📕 &nbsp;**The Use of Artificial Intelligence in Military Simulation Training: Techniques, Applications, and Future Directions**<br />
  <sub>Book chapter · Springer · 2026</sub>
- 📄 &nbsp;**From Raw Telemetry to Mission Debriefing: A 3D Visualization Engine and the End-to-End Pipeline for UAS Search-and-Rescue Training Analysis**<br />
  <sub>Journal · *Simulation Modelling Practice and Theory* (Elsevier) · under review</sub>
- 📄 &nbsp;**Skyris: Deterministic Replay and In-Place Correction for Aircraft Flight-Training Debriefing**<br />
  <sub>Journal · *Journal of Aerospace Information Systems* (AIAA) · under review</sub>

### ~/research

- 🛠 &nbsp;**Ikaros** &nbsp;<sub>STM32F405 · C</sub><br />
  Flight data recorder on a custom PCB: bare-metal Mahony AHRS and Kalman filtering, logging at 100 Hz.<br />
  [Write-up →](https://georgekiritsis.com/writing/ikaros-flight-computer.html)
- 🎮 &nbsp;**Skyris** &nbsp;<sub>C++20 · OpenGL 4.6</sub><br />
  Deterministic flight-replay engine with PBR, ECS, adaptive-LOD terrain and Lua scripting.<br />
  [Write-up →](https://georgekiritsis.com/writing/skyris-engine.html)
- 🌲 &nbsp;**Phase-Aware Isolation Forest**<br />
  Flags pilot-error events separately for each flight phase, benchmarked against LOF and One-Class SVM.<br />
  [Write-up →](https://georgekiritsis.com/writing/phase-aware-anomaly-detection.html)

<sub>Code to be released alongside the publications. More writing at [georgekiritsis.com/writing](https://georgekiritsis.com/writing/).</sub>

### ~/open-source

- 📝 &nbsp;**[Scribe](https://github.com/Scribe-IDE/Scribe)** &nbsp;<sub>Rust · TypeScript · Tauri 2</sub><br />
  Offline LaTeX + Python editor that keeps papers reproducible: notebook figures and values flow into the PDF, and only stale notebooks rerun.<br />
  [scribe.georgekiritsis.com →](https://scribe.georgekiritsis.com)
- 🔬 &nbsp;**[glassbox](https://github.com/GeorgeKiritsis/glassbox)** &nbsp;<sub>JavaScript · Agent Skills</sub><br />
  Claude Code skill that explains a CS idea by running it, as step-through figures built from the real computation.<br />
  [Gallery →](https://georgekiritsis.github.io/glassbox/)
  <details><summary><sub>preview</sub></summary><br /><img src="previews/glassbox.webp" alt="glassbox: Dijkstra's algorithm stepped through edge by edge" width="100%" /></details>
- 🏛️ &nbsp;**[Living Athens](https://github.com/GeorgeKiritsis/Living-Athens)** &nbsp;<sub>TypeScript · three.js · Cloudflare Workers</sub><br />
  Central Athens in 3D, with live planes, buses, metro and tram under the real sun and weather.<br />
  [living-athens.georgekiritsis.com →](https://living-athens.georgekiritsis.com/)
  <details><summary><sub>preview</sub></summary><br /><img src="previews/living-athens.webp" alt="Living Athens: central Athens in 3D with live vehicles" width="100%" /></details>
- ⚡ &nbsp;**[csv.h](https://github.com/GeorgeKiritsis/Csv.h)** &nbsp;<sub>C99</sub><br />
  Single-header RFC 4180 CSV library with a zero-allocation streaming core, fuzzed clean and 2.6–4.3× faster than libcsv.
- 📓 &nbsp;**[folio.nvim](https://github.com/GeorgeKiritsis/folio.nvim)** &nbsp;<sub>Lua · Python</sub><br />
  Jupyter notebooks in Neovim, with outputs, LaTeX and plots rendered inline.
- 🍎 &nbsp;**[Apple Silicon OpenGL Setup](https://github.com/GeorgeKiritsis/Apple-Silicon-Opengl-Setup-Script)** &nbsp;<sub>Shell · C</sub><br />
  One-command OpenGL toolchain (GLFW, GLAD, cglm, sokol) for ARM Macs.
- 🕹️ &nbsp;**[CHIP-8 Emulator](https://github.com/GeorgeKiritsis/Chip-8-Emulator)** *(unfinished)* &nbsp;<sub>C99 · SDL2</sub><br />
  CHIP-8 interpreter in C. The SDL2 window and main loop work; the CPU is next.<br />
  [Roadmap →](https://github.com/GeorgeKiritsis/Chip-8-Emulator#roadmap)
- 🏓 &nbsp;**[Pong](https://github.com/GeorgeKiritsis/Pong_C)** *(unfinished)* &nbsp;<sub>C99 · SDL2</sub><br />
  Two-player Pong with pixel-font menus and character customisation: each player picks their paddle colour before the match.<br />
  [Roadmap →](https://github.com/GeorgeKiritsis/Pong_C#roadmap)

### ~/coursework

- 🌐 &nbsp;**[Static File HTTP Server](https://github.com/GeorgeKiritsis/Static-File-Http-Server)** &nbsp;<sub>C++ · Computer Networks I</sub><br />
  HTTP server from raw sockets: request parsing, routing, static files with MIME types, and concurrent clients through `select()`.
- 🕸️ &nbsp;**[Java Web Crawler](https://github.com/GeorgeKiritsis/Java-Web-Crawler)** &nbsp;<sub>Java · Data Structures and Algorithms</sub><br />
  Recursive crawler that builds the site's link graph as an adjacency matrix and finds its most referenced pages.

### ~/production

- 🌦️ &nbsp;**Official HNMS weather app** &nbsp;<sub>Android · iOS · Web</sub><br />
  Sole developer across the full stack, from the GRIB-processing backend to the AI-powered map engine and the mobile client.<br />
  [Google Play →](https://play.google.com/store/apps/details?id=gr.hnms.app.android) &nbsp;·&nbsp; [App Store →](https://apps.apple.com/gr/app/%CE%B5%CE%BC%CF%85/id6809139019)

### ~/hackathons

- 🧵 &nbsp;**[Thread AI](https://thread-ai-athens.vercel.app/)** &nbsp;<sub>Apps4Athens 3.0 · City of Athens</sub><br />
  Readiness planner for life events such as opening a café or going freelance, built from the national Mitos registry of procedures.

### ~/toolbox

<p align="center">
  <img src="https://skillicons.dev/icons?i=c,cpp,rust,python,ts,pytorch,tensorflow,sklearn,fastapi,nginx,linux,git,latex&perline=13" />
</p>

<p align="center"><sub>My development environment is in <a href="https://github.com/GeorgeKiritsis/Dotfiles"><b>Dotfiles</b></a>, the macOS configuration I work in every day.</sub></p>
