import json
from pathlib import Path

SCRATCH = Path(r"C:\Users\amans\.gemini\antigravity\brain\943894af-d312-4903-b36b-935e0caa7698\scratch")
OUT_ROOT = Path(r"E:\AmSach")
ASSETS = OUT_ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

data = json.loads((SCRATCH / "clean_public_catalog.json").read_text(encoding="utf-8"))
ranked = data["ranked"]
merged_prs = data["ext_merged"]  # Already sorted by upstream repo stars desc!
open_prs = data["ext_open"]      # Already sorted by upstream repo stars desc!
stats = data.get("stats", {})

merged_repos = len({p["repo"] for p in merged_prs})
cal_total = stats.get("contributionCalendar", {}).get("totalContributions", 1083)

def clean(text: str) -> str:
    return (text or "").replace("\u2014", "-").replace("\u2013", "-")

def escape_xml(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

tier_s = ranked[:16]
tier_a = ranked[16:42]
tier_b = ranked[42:82]
tier_c = ranked[82:]

def make_banner_svg(mode: str) -> str:
    if mode == "dark":
        bg, card, inset, border = "#050507", "#0B0D12", "#12151E", "#232836"
        fg, muted, dim = "#F4F5F7", "#A3ACBE", "#6E788C"
        em, em_bg, am, am_bg = "#34D399", "#062B22", "#FBBF24", "#2A1E08"
    else:
        bg, card, inset, border = "#FAF7F2", "#FFFFFF", "#F1EDE4", "#D9D2C5"
        fg, muted, dim = "#111318", "#434B5C", "#667085"
        em, em_bg, am, am_bg = "#047857", "#E6F4EF", "#B45309", "#FEF3C7"

    top4 = ranked[:4]
    bars_svg = []
    y0 = 148
    for idx, r in enumerate(top4):
        y = y0 + idx * 43
        bars_svg.append(f'''
  <g transform="translate(642, {y})">
    <text x="0" y="13" fill="{fg}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">#{r["rank"]} {escape_xml(r["name"])}</text>
    <text x="468" y="13" text-anchor="end" fill="{am}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">{r["tcs"]}/100</text>
    <rect x="0" y="21" width="468" height="7" rx="3.5" fill="{inset}"/>
    <rect x="0" y="21" width="{int(468 * (r['tcs']/100.0))}" height="7" rx="3.5" fill="{em if idx > 0 else am}"/>
  </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="352" viewBox="0 0 1160 352" role="img" aria-label="Aman Sachan Engineering Index">
  <rect width="1160" height="352" rx="20" fill="{bg}"/>
  <rect x="12" y="12" width="1136" height="328" rx="16" fill="{card}" stroke="{border}" stroke-width="1"/>
  <line x1="612" y1="36" x2="612" y2="316" stroke="{border}" stroke-width="1"/>

  <text x="42" y="54" fill="{em}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="700" letter-spacing="1.4">AMSACH // PUBLIC SYSTEMS &amp; OSS INDEX</text>
  <text x="42" y="102" fill="{fg}" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="38" font-weight="800" letter-spacing="-1">Aman Sachan</text>
  <text x="42" y="132" fill="{muted}" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="14.5">Compression, Edge AI, ROS2 Robotics &amp; Low-Latency C++</text>

  <g transform="translate(42, 162)">
    <rect width="126" height="72" rx="10" fill="{inset}" stroke="{border}" stroke-width="1"/>
    <text x="14" y="26" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" font-weight="700">PUBLIC REPOS</text>
    <text x="14" y="56" fill="{fg}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="800">{len(ranked)}</text>

    <rect x="138" width="126" height="72" rx="10" fill="{am_bg}" stroke="{border}" stroke-width="1"/>
    <text x="152" y="26" fill="{am}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" font-weight="700">FLAGSHIPS</text>
    <text x="152" y="56" fill="{fg}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="800">{len(tier_s)}</text>

    <rect x="276" width="126" height="72" rx="10" fill="{em_bg}" stroke="{border}" stroke-width="1"/>
    <text x="290" y="26" fill="{em}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" font-weight="700">MERGED OSS</text>
    <text x="290" y="56" fill="{fg}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="800">{len(merged_prs)}</text>

    <rect x="414" width="126" height="72" rx="10" fill="{inset}" stroke="{border}" stroke-width="1"/>
    <text x="428" y="26" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" font-weight="700">12M ACTIVITY</text>
    <text x="428" y="56" fill="{fg}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="800">{cal_total}</text>
  </g>

  <text x="42" y="268" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">45-76 TPS in 6GB VRAM (MAPLE) | 100ms ROS2 VoxelNav | iDEX #9</text>
  <text x="42" y="289" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">{len(merged_prs)} Merged PRs across {merged_repos} Repos (tensorflow, Dism++, paper-search)</text>
  <text x="42" y="310" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">Portfolio: https://amsach.github.io/ | doi:10.5281/zenodo.24344372</text>

  <text x="642" y="54" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="700" letter-spacing="1.2">ALL {len(ranked)} PUBLIC REPOS RANKED BY COMPLEXITY</text>
  <g transform="translate(642, 70)">
    <rect x="0" y="0" width="110" height="36" rx="8" fill="{am_bg}" stroke="{border}"/>
    <text x="55" y="22" text-anchor="middle" fill="{am}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">Tier S: {len(tier_s)}</text>
    <rect x="118" y="0" width="110" height="36" rx="8" fill="{em_bg}" stroke="{border}"/>
    <text x="173" y="22" text-anchor="middle" fill="{em}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">Tier A: {len(tier_a)}</text>
    <rect x="236" y="0" width="110" height="36" rx="8" fill="{inset}" stroke="{border}"/>
    <text x="291" y="22" text-anchor="middle" fill="{fg}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">Tier B: {len(tier_b)}</text>
    <rect x="354" y="0" width="114" height="36" rx="8" fill="{inset}" stroke="{border}"/>
    <text x="411" y="22" text-anchor="middle" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">Tier C: {len(tier_c)}</text>
  </g>
  <text x="642" y="132" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700" letter-spacing="1.1">TOP 4 BY TECHNICAL DEPTH &amp; BENCHMARKS</text>
  {''.join(bars_svg)}
</svg>'''

(ASSETS / "dossier-dark.svg").write_text(make_banner_svg("dark"), encoding="utf-8")
(ASSETS / "dossier-light.svg").write_text(make_banner_svg("light"), encoding="utf-8")

def make_table(items):
    lines = [
        "| Rank | Score | Project | Stack | What It Does |",
        "|:---:|:---:|:---|:---:|:---|",
    ]
    for r in items:
        desc_short = clean(r["desc"]).replace("|", "/").replace("\n", " ")
        if len(desc_short) > 170:
            desc_short = desc_short[:167].rstrip() + "..."
        star_txt = f" ({r['stars']}★)" if r["stars"] > 0 else ""
        lines.append(f"| **#{r['rank']}** | `{r['tcs']}` | [**{r['name']}**]({r['url']}){star_txt} | `{r['language']}` | {desc_short} |")
    return "\n".join(lines)

def star_label(n: int) -> str:
    if n >= 1000:
        return f"{n/1000:.1f}k★"
    return f"{n}★" if n > 0 else "-"

top_merged_rows = "\n".join(
    f"| **{star_label(p['stars'])}** | [`{p['repo']}`](https://github.com/{p['repo']}) | [#{p['number']}]({p['url']}) | `MERGED` | {clean(p['title']).replace('|', '/')} |"
    for p in merged_prs[:15]
)

top_open_rows = "\n".join(
    f"| **{star_label(p['stars'])}** | [`{p['repo']}`](https://github.com/{p['repo']}) | [#{p['number']}]({p['url']}) | `OPEN` | {clean(p['title']).replace('|', '/')} |"
    for p in open_prs[:12]
) + "\n| **100k+★** | [`ggml-org/llama.cpp`](https://github.com/ggml-org/llama.cpp) | [#31894](https://github.com/ggml-org/llama.cpp/discussions/31894) | `SHOWCASE` | MAPLE Sub-5GB Gemma 4 26B & DeepSeek-V2-Lite In-VRAM Inference Discussion |"

all_merged_rows = "\n".join(
    f"| {i} | **{star_label(p['stars'])}** | [`{p['repo']}`](https://github.com/{p['repo']}) | [#{p['number']}]({p['url']}) | {clean(p['title']).replace('|', '/')} |"
    for i, p in enumerate(merged_prs, 1)
)

md = f'''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/dossier-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/dossier-light.svg" />
  <img alt="Aman Sachan Public Systems & OSS Index" src="./assets/dossier-dark.svg" width="100%" />
</picture>

<p align="center">
  <a href="https://amsach.github.io/"><img src="https://img.shields.io/badge/Neovim%20Portfolio-amsach.github.io-10B981?style=for-the-badge" alt="Neovim Portfolio" /></a>
  <a href="https://amsach.github.io/maple/"><img src="https://img.shields.io/badge/MAPLE%20Research-amsach.github.io%2Fmaple-F59E0B?style=for-the-badge" alt="MAPLE Research" /></a>
  <a href="https://huggingface.co/AmSach"><img src="https://img.shields.io/badge/HuggingFace-AmSach-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="HuggingFace" /></a>
  <a href="https://scholar.google.com/citations?user=dfgiWLYAAAAJ&hl=en"><img src="https://img.shields.io/badge/Google%20Scholar-Aman%20Sachan-4285F4?style=for-the-badge&logo=googlescholar&logoColor=white" alt="Google Scholar" /></a>
  <a href="https://doi.org/10.5281/zenodo.24344372"><img src="https://img.shields.io/badge/Zenodo%20DOI-10.5281%2Fzenodo.24344372-0284C7?style=for-the-badge" alt="Zenodo DOI" /></a>
  <a href="https://kaggle.com/amansachan"><img src="https://img.shields.io/badge/Kaggle-AmSach-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" alt="Kaggle" /></a>
  <a href="mailto:amansachan92905@gmail.com"><img src="https://img.shields.io/badge/Email-amansachan92905%40gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

I build things that usually refuse to fit where I run them: 35B MoE models inside a 6 GB laptop GPU (**MAPLE** + consolidated `qwen4/`), C++/SIMD range coders beating Zstd L22 (**middleout-lattice**), 100ms ROS2 voxel SLAM on Jetsons (**voxelnav**), C++20 arbitrage engines, continuous meaning field transformers, and space contingency simulators (**DefSpace**, iDEX PRIME X #9).

**{len(ranked)} public repos** · **{len(merged_prs)} merged upstream PRs** across {merged_repos} repos · **{len(open_prs)} active open PRs** · **{cal_total} contributions this year**. Ranked hardest-first below by technical complexity, architectural depth, and working benchmarks. Browse the full interactive Neovim portfolio at **[amsach.github.io](https://amsach.github.io/)**.

---

## Upstream Open Source (Sorted by Repo Scale)

### Merged Upstream PRs (`{len(merged_prs)}` Merged across `{merged_repos}` Repos)

| Repo Stars | Upstream Repository | PR | Status | Fix / Contribution |
|:---:|:---|:---:|:---:|:---|
{top_merged_rows}

### Notable Active Open PRs (`{len(open_prs)}` Open Upstream) & Discussions

| Repo Stars | Upstream Repository | PR | Status | Fix / Contribution |
|:---:|:---|:---:|:---:|:---|
{top_open_rows}

<details>
<summary><strong>See all {len(merged_prs)} merged upstream PRs (sorted by repo stars)</strong></summary>

| # | Stars | Upstream Repository | PR | Title |
|:---:|:---:|:---|:---:|:---|
{all_merged_rows}

</details>

---

## Tier S: Flagship Systems & Deep Research (`#1 - #{len(tier_s)}`)

{make_table(tier_s)}

---

## Tier A: Core AI, Kernels, Quant & Applied Products (`#{tier_a[0]['rank']} - #{tier_a[-1]['rank']}`, {len(tier_a)} Repos)

{make_table(tier_a)}

---

## All Remaining Public Work (`#{tier_b[0]['rank']} - #{len(ranked)}`)

<details>
<summary><strong>Tier B: Protocols, Networking, Security & Compilers (#{tier_b[0]['rank']} - #{tier_b[-1]['rank']}, {len(tier_b)} Repos)</strong></summary>

{make_table(tier_b)}

</details>

<details>
<summary><strong>Tier C: Tooling, Archives & Experiments (#{tier_c[0]['rank']} - #{len(ranked)}, {len(tier_c)} Repos)</strong></summary>

{make_table(tier_c)}

</details>

---

## Find Me

- **Portfolio (Neovim Terminal):** [amsach.github.io](https://amsach.github.io/)
- **MAPLE Research Site:** [amsach.github.io/maple](https://amsach.github.io/maple/)
- **HuggingFace Weights:** [huggingface.co/AmSach](https://huggingface.co/AmSach)
- **Google Scholar:** [Aman Sachan](https://scholar.google.com/citations?user=dfgiWLYAAAAJ&hl=en)
- **Zenodo Preprint DOI:** [10.5281/zenodo.24344372](https://doi.org/10.5281/zenodo.24344372)
- **Instagram:** [@i.amsach](https://www.instagram.com/i.amsach) | **LinkedIn:** [theamansachan](https://www.linkedin.com/in/theamansachan) | **Email:** [amansachan92905@gmail.com](mailto:amansachan92905@gmail.com)
'''

for check_name, content in [
    ("README.md", md),
    ("dossier-dark.svg", (ASSETS / "dossier-dark.svg").read_text(encoding="utf-8")),
    ("dossier-light.svg", (ASSETS / "dossier-light.svg").read_text(encoding="utf-8")),
]:
    assert "\u2014" not in content and "\u2013" not in content, f"Em/en dash detected in {check_name}"
    low = content.lower()
    for bad in ("bais", "buyer-acquisition", "middleout-lattice-internal", "sentience-final", "hive-fixes", "qwen4-maple"):
        assert bad not in low, f"Forbidden leak {bad} detected in {check_name}"

(OUT_ROOT / "README.md").write_text(md, encoding="utf-8", newline="\n")
print("Wrote E:\\AmSach\\README.md and assets SVGs cleanly with zero leaks and zero em/en dashes.")
