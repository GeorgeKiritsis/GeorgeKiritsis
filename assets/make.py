"""Builds the SVG cards for the profile README:  python3 assets/make.py"""
import html, os, random

OUT = os.path.dirname(os.path.abspath(__file__))
BG, BORDER, TEXT, DIM, FAINT = "#121212", "#2a2a2a", "#e6e6e6", "#9a9a9a", "#2c2c2c"
ORANGE, GREEN = "#f0913a", "#8fc79a"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,monospace"
LANG = {"Rust": "#dea584", "TypeScript": "#3178c6", "Tauri 2": "#ffc131", "C99": "#a8b9cc", "C": "#a8b9cc",
        "Lua": "#6c8ae4", "Python": "#3572a5", "Shell": "#89e051", "C++20": "#f34b7d", "OpenGL": "#5586a4",
        "STM32": "#3ca4e6", "scikit-learn": "#f7931e", "Neovim": "#57a143", "Android": "#3ddc84",
        "iOS": "#cccccc", "Web": "#e34c26", "GRIB": "#8fc79a", "Next.js": "#cccccc", "LLM": "#d97757"}


def esc(s):
    return html.escape(s, quote=True)


def wrap(text, width_px, size):
    per = int(width_px / (size * 0.53))
    lines, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + 1 > per and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur] if cur else lines


def binary(x, y, w, h, color, seed, size=11):
    """faint 0/1 field like the banner, fading to the left"""
    rnd = random.Random(seed)
    out, cols, rows = [], int(w / (size * 0.62)), int(h / (size * 1.3))
    for r in range(rows):
        line = "".join(rnd.choice("01") if rnd.random() < (c / cols) ** 1.6 else " " for c in range(cols))
        out.append(f'<text x="{x}" y="{y + (r + 1) * size * 1.3:.0f}" xml:space="preserve">{line}</text>')
    return (f'<g font-family="{MONO}" font-size="{size}" fill="{color}" opacity="0.16">' + "".join(out) + "</g>")


def card(name, w, h, label, title, desc, tags, accent, link_text=None, seed=0, desc_size=13.5):
    pad = 24
    y = pad + 12
    body = [binary(w * 0.55, 4, w * 0.45 - 6, 70, accent, seed)]
    body.append(f'<text x="{pad}" y="{y}" font-family="{MONO}" font-size="11" fill="{accent}" letter-spacing="1.2">{esc(label)}</text>')
    y += 30
    body.append(f'<text x="{pad}" y="{y}" font-family="{SANS}" font-size="21" font-weight="700" fill="{TEXT}">{esc(title)}</text>')
    y += 10
    for line in wrap(desc, w - 2 * pad, desc_size):
        y += desc_size * 1.5
        body.append(f'<text x="{pad}" y="{y:.0f}" font-family="{SANS}" font-size="{desc_size}" fill="{DIM}">{esc(line)}</text>')
    x, ty = pad, h - pad
    for t in tags:
        c = LANG.get(t, DIM)
        body.append(f'<circle cx="{x + 5}" cy="{ty - 4}" r="5" fill="{c}"/>')
        body.append(f'<text x="{x + 15}" y="{ty}" font-family="{SANS}" font-size="12.5" fill="{DIM}">{esc(t)}</text>')
        x += 15 + len(t) * 6.7 + 16
    if link_text:
        body.append(f'<text x="{w - pad}" y="{ty}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{accent}">{esc(link_text)}</text>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
           f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{BG}" stroke="{BORDER}"/>'
           f'<rect x="0.5" y="12" width="3" height="{h - 24}" rx="1.5" fill="{accent}"/>'
           + "".join(body) + "</svg>")
    open(os.path.join(OUT, name + ".svg"), "w").write(svg)


def stats(name, items):
    w, h = 880, 112
    cell = w / len(items)
    body = []
    for i, (big, small, accent) in enumerate(items):
        cx = cell * i + cell / 2
        if i:
            body.append(f'<line x1="{cell * i}" y1="26" x2="{cell * i}" y2="{h - 26}" stroke="{BORDER}"/>')
        body.append(f'<text x="{cx}" y="54" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="700" fill="{accent}">{esc(big)}</text>')
        body.append(f'<text x="{cx}" y="80" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{DIM}" letter-spacing="0.6">{esc(small)}</text>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
           f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{BG}" stroke="{BORDER}"/>'
           + "".join(body) + "</svg>")
    open(os.path.join(OUT, name + ".svg"), "w").write(svg)


stats("highlights", [
    ("8.9 / 10", "B.SC. CS · HAFA 2026", ORANGE),
    ("100 / 100", "BEST THESIS AWARD", GREEN),
    ("3", "PUBLICATIONS", ORANGE),
    ("16.3M", "FUZZ RUNS, 0 ERRORS", GREEN),
])

W, H = 430, 208
card("scribe", W, H, "OPEN SOURCE · SCRIBE-IDE", "Scribe",
     "Offline LaTeX + Python editor that keeps papers reproducible. Notebook figures and measured values, "
     "with their uncertainty, flow into the PDF, and only stale notebooks rerun.",
     ["Rust", "TypeScript", "Tauri 2"], ORANGE, seed=1)
card("csv", W, H, "OPEN SOURCE · SINGLE HEADER", "csv.h",
     "RFC 4180 CSV library with a zero-allocation streaming core. Differentially tested over ~19M fields, "
     "16.3M libFuzzer runs under ASan/UBSan, 2.6–4.3× faster than libcsv.",
     ["C99"], GREEN, seed=2)
card("folio", W, H, "OPEN SOURCE · NEOVIM PLUGIN", "folio.nvim",
     "Jupyter notebooks in Neovim: edit .ipynb with real Vim, run cells on a kernel, and see outputs, "
     "rendered LaTeX and braille matplotlib plots inline.",
     ["Lua", "Python", "Neovim"], GREEN, seed=3)
card("opengl", W, H, "OPEN SOURCE · TOOLING", "Apple Silicon OpenGL Setup",
     "One-command OpenGL toolchain for ARM Macs: GLFW, GLAD, cglm and sokol, with a starter project "
     "so you can go straight to graphics code.",
     ["Shell", "C"], ORANGE, seed=4)

RW, RH = 284, 222
card("ikaros", RW, RH, "HARDWARE", "Ikaros",
     "Flight data recorder on a custom STM32F405 PCB. Bare-metal Mahony AHRS and Kalman filtering, logging at 100 Hz.",
     ["C", "STM32"], ORANGE, "deep-dive →", seed=5, desc_size=13)
card("skyris", RW, RH, "ENGINE", "Skyris",
     "Deterministic flight replay in C++20 / OpenGL 4.6: PBR, ECS, adaptive-LOD terrain and Lua scripting.",
     ["C++20", "OpenGL"], GREEN, "deep-dive →", seed=6, desc_size=13)
card("anomaly", RW, RH, "MACHINE LEARNING", "Phase-Aware IF",
     "Isolation Forest that flags pilot-error events per flight phase, benchmarked against LOF and One-Class SVM.",
     ["Python", "scikit-learn"], ORANGE, "deep-dive →", seed=7, desc_size=13)

card("hnms", W, H, "PRODUCTION · HNMS", "Official HNMS weather app",
     "Sole developer across the full stack: the GRIB-processing backend, the AI-powered map engine and "
     "the mobile client.",
     ["Android", "iOS", "Web"], GREEN, seed=8)
card("thread", W, H, "HACKATHON · APPS4ATHENS 3.0", "Thread AI",
     "Readiness planner for life events. Describe the goal and it builds an ordered, source-linked action "
     "plan from the national Mitos registry of procedures.",
     [], ORANGE, "try it →", seed=9)
