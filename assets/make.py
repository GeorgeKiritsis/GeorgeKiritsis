"""Builds the SVG cards for the profile README:  python3 assets/make.py
Each card comes in a light and a dark version (README picks one with <picture>)."""
import html, os

OUT = os.path.dirname(os.path.abspath(__file__))
THEMES = {
    "light": dict(bg="#ffffff", border="#d0d7de", title="#1f2328", text="#59636e"),
    "dark": dict(bg="#0d1117", border="#30363d", title="#e6edf3", text="#9198a1"),
}
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def wrap(text, width_px, size):
    per = int(width_px / (size * 0.49))
    lines, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + 1 > per and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur] if cur else lines


def card(name, w, h, title, desc, footer):
    pad = 20
    for theme, c in THEMES.items():
        body = [f'<text x="{pad}" y="{pad + 18}" font-size="17" font-weight="600" fill="{c["title"]}">{html.escape(title)}</text>']
        y = pad + 22
        for line in wrap(desc, w - 2 * pad, 13.5):
            y += 21
            body.append(f'<text x="{pad}" y="{y}" font-size="13.5" fill="{c["text"]}">{html.escape(line)}</text>')
        body.append(f'<text x="{pad}" y="{h - pad}" font-size="12" fill="{c["text"]}">{html.escape(footer)}</text>')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{SANS}">'
               f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" fill="{c["bg"]}" stroke="{c["border"]}"/>'
               + "".join(body) + "</svg>")
        open(os.path.join(OUT, f"{name}-{theme}.svg"), "w").write(svg)


W, H = 430, 170
card("scribe", W, H, "Scribe",
     "Offline LaTeX + Python editor that keeps papers reproducible. Notebook figures and measured values, "
     "with their uncertainty, flow into the PDF, and only stale notebooks rerun.",
     "Rust · TypeScript · Tauri 2")
card("csv", W, H, "csv.h",
     "Single-header RFC 4180 CSV library with a zero-allocation streaming core. Differentially tested "
     "and fuzzed under ASan/UBSan; 2.6–4.3× faster than libcsv.",
     "C99")
card("folio", W, H, "folio.nvim",
     "Jupyter notebooks in Neovim: edit .ipynb with real Vim, run cells on a kernel, and see outputs, "
     "rendered LaTeX and braille plots inline.",
     "Lua · Python")
card("opengl", W, H, "Apple Silicon OpenGL Setup",
     "One-command OpenGL toolchain for ARM Macs (GLFW, GLAD, cglm, sokol) with a starter project.",
     "Shell · C")

RW, RH = 284, 180
card("ikaros", RW, RH, "Ikaros",
     "Flight data recorder on a custom STM32F405 PCB, with bare-metal Mahony AHRS and Kalman filtering at 100 Hz.",
     "C · embedded")
card("skyris", RW, RH, "Skyris",
     "Deterministic flight replay engine: PBR, ECS, adaptive-LOD terrain and Lua scripting.",
     "C++20 · OpenGL 4.6")
card("anomaly", RW, RH, "Phase-Aware Isolation Forest",
     "Flags pilot-error events per flight phase, benchmarked against LOF and One-Class SVM.",
     "Python · scikit-learn")

card("hnms", W, H, "HNMS weather app",
     "Official app of the Hellenic National Meteorological Service. Sole developer: GRIB-processing backend, "
     "AI-powered map engine and mobile client.",
     "Production · Android, iOS, Web")
card("thread", W, H, "Thread AI",
     "Readiness planner for life events: builds an ordered, source-linked action plan from the national "
     "Mitos registry of administrative procedures.",
     "Hackathon · Apps4Athens 3.0, City of Athens")
