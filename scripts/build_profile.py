import json
from pathlib import Path

SCRATCH = Path(r"C:\Users\amans\.gemini\antigravity\brain\943894af-d312-4903-b36b-935e0caa7698\scratch")
OUT_ROOT = Path(r"E:\AmSach")
ASSETS = OUT_ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

ranked = json.loads((SCRATCH / "ranked_catalog.json").read_text(encoding="utf-8"))
oss = json.loads((SCRATCH / "oss_complete.json").read_text(encoding="utf-8"))

# Enforce zero em/en dashes everywhere
def clean(text: str) -> str:
    return (text or "").replace("\u2014", "-").replace("\u2013", "-")

for item in ranked:
    for k in ("highlight", "summary", "why", "domain", "status"):
        item[k] = clean(item[k])

tier_counts = {t: sum(1 for r in ranked if r["tier"] == t) for t in ["S", "A", "B", "C", "D"]}
domain_counts = {}
for r in ranked:
    domain_counts[r["domain"]] = domain_counts.get(r["domain"], 0) + 1

merged_prs = oss["ext_merged"]
open_prs = oss["ext_open"]
merged_repos = len({p["repo"] for p in merged_prs})
cal_total = oss["stats"]["contributionCalendar"]["totalContributions"]
total_commits = oss["stats"]["totalCommitContributions"]
total_prs = oss["stats"]["totalPullRequestContributions"]

def escape_xml(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def make_banner_svg(mode: str) -> str:
    if mode == "dark":
        bg = "#050507"
        card = "#0B0D12"
        inset = "#12151E"
        border = "#232836"
        fg = "#F4F5F7"
        muted = "#A3ACBE"
        dim = "#6E788C"
        em = "#34D399"
        em_bg = "#062B22"
        am = "#FBBF24"
        am_bg = "#2A1E08"
    else:
        bg = "#FAF7F2"
        card = "#FFFFFF"
        inset = "#F1EDE4"
        border = "#D9D2C5"
        fg = "#111318"
        muted = "#434B5C"
        dim = "#667085"
        em = "#047857"
        em_bg = "#E6F4EF"
        am = "#B45309"
        am_bg = "#FEF3C7"

    top4 = ranked[:4]
    bars_svg = []
    y0 = 148
    for idx, r in enumerate(top4):
        y = y0 + idx * 43
        bars_svg.append(f'''
  <g transform="translate(642, {y})">
    <text x="0" y="13" fill="{fg}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">#{r["rank"]} {escape_xml(r["name"])}</text>
    <text x="468" y="13" text-anchor="end" fill="{am}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">{r["score"]}/100</text>
    <rect x="0" y="21" width="468" height="7" rx="3.5" fill="{inset}"/>
    <rect x="0" y="21" width="{int(468 * (r['score']/100.0))}" height="7" rx="3.5" fill="{em if idx > 0 else am}"/>
  </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="352" viewBox="0 0 1160 352" role="img" aria-label="Aman Sachan Engineering Complexity Dossier">
  <rect width="1160" height="352" rx="20" fill="{bg}"/>
  <rect x="12" y="12" width="1136" height="328" rx="16" fill="{card}" stroke="{border}" stroke-width="1"/>
  <line x1="612" y1="36" x2="612" y2="316" stroke="{border}" stroke-width="1"/>

  <text x="42" y="54" fill="{em}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="700" letter-spacing="1.4">SYSTEMS &amp; AI ENGINEERING LEDGER // TCS-100 RANKED</text>
  <text x="42" y="102" fill="{fg}" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="38" font-weight="800" letter-spacing="-1">Aman Sachan</text>
  <text x="42" y="132" fill="{muted}" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="14.5">Sub-2-BPW MoE Pruning, C++20 Coders &amp; Causal ML</text>

  <g transform="translate(42, 162)">
    <rect width="126" height="72" rx="10" fill="{inset}" stroke="{border}" stroke-width="1"/>
    <text x="14" y="26" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" font-weight="700">SYSTEMS</text>
    <text x="14" y="56" fill="{fg}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="800">{len(ranked)}</text>

    <rect x="138" width="126" height="72" rx="10" fill="{am_bg}" stroke="{border}" stroke-width="1"/>
    <text x="152" y="26" fill="{am}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" font-weight="700">TIER S (85+)</text>
    <text x="152" y="56" fill="{fg}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="800">{tier_counts['S']}</text>

    <rect x="276" width="126" height="72" rx="10" fill="{em_bg}" stroke="{border}" stroke-width="1"/>
    <text x="290" y="26" fill="{em}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" font-weight="700">MERGED OSS</text>
    <text x="290" y="56" fill="{fg}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="800">{len(merged_prs)}</text>

    <rect x="414" width="126" height="72" rx="10" fill="{inset}" stroke="{border}" stroke-width="1"/>
    <text x="428" y="26" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" font-weight="700">12M ACTIVITY</text>
    <text x="428" y="56" fill="{fg}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="800">{cal_total}</text>
  </g>

  <text x="42" y="268" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">41.5-101.0 TPS 6GB VRAM (MAPLE) | 7.18 Weissman (Middleout)</text>
  <text x="42" y="289" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">59 Merged OSS PRs across 53 Repos | 65 Active Open PRs</text>
  <text x="42" y="310" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">Index: https://amsach.github.io/ | doi:10.5281/zenodo.24344372</text>

  <text x="642" y="54" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="700" letter-spacing="1.2">TIER DISTRIBUTION (ALL 123 NON-FORK REPOS)</text>
  <g transform="translate(642, 70)">
    <rect x="0" y="0" width="86" height="36" rx="8" fill="{am_bg}" stroke="{border}"/>
    <text x="43" y="22" text-anchor="middle" fill="{am}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">S: {tier_counts['S']}</text>
    <rect x="94" y="0" width="86" height="36" rx="8" fill="{em_bg}" stroke="{border}"/>
    <text x="137" y="22" text-anchor="middle" fill="{em}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">A: {tier_counts['A']}</text>
    <rect x="188" y="0" width="86" height="36" rx="8" fill="{inset}" stroke="{border}"/>
    <text x="231" y="22" text-anchor="middle" fill="{fg}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">B: {tier_counts['B']}</text>
    <rect x="282" y="0" width="86" height="36" rx="8" fill="{inset}" stroke="{border}"/>
    <text x="325" y="22" text-anchor="middle" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">C: {tier_counts['C']}</text>
    <rect x="376" y="0" width="92" height="36" rx="8" fill="{inset}" stroke="{border}"/>
    <text x="422" y="22" text-anchor="middle" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700">D: {tier_counts['D']}</text>
  </g>
  <text x="642" y="132" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700" letter-spacing="1.1">TOP RANKED BY TECHNICAL COMPLEXITY &amp; SOUNDNESS</text>
  {''.join(bars_svg)}
</svg>'''

(ASSETS / "dossier-dark.svg").write_text(make_banner_svg("dark"), encoding="utf-8")
(ASSETS / "dossier-light.svg").write_text(make_banner_svg("light"), encoding="utf-8")

def md_link(item):
    if item["url"]:
        return f"[**{item['name']}**]({item['url']})"
    return f"**{item['name']}** *(Private)*"

def fmt_axes(ax):
    return f"`{ax['algo']}/{ax['systems']}/{ax['soundness']}/{ax['independence']}/{ax['validation']}`"

def make_table(items, include_why=False):
    if include_why:
        lines = [
            "| Rank | Score | Repository | Domain | Stack | Engineering Architecture & Verified Evidence |",
            "|:---:|:---:|:---|:---|:---:|:---|",
        ]
        for r in items:
            extra = f" ([Live]({r['homepage']}))" if r["homepage"] and not r["isPrivate"] else ""
            lines.append(
                f"| **#{r['rank']}** | `{r['score']}` ({r['tier']}) | {md_link(r)}{extra} | {r['domain']} | `{r['primaryLang']}` | {r['highlight']}. {r['summary']} |"
            )
    else:
        lines = [
            "| Rank | Score | Repository | Domain | Stack | Architectural Summary |",
            "|:---:|:---:|:---|:---|:---:|:---|",
        ]
        for r in items:
            extra = f" ([Live]({r['homepage']}))" if r["homepage"] and not r["isPrivate"] else ""
            lines.append(
                f"| **#{r['rank']}** | `{r['score']}` | {md_link(r)}{extra} | {r['domain']} | `{r['primaryLang']}` | {r['highlight']} - {r['why']} |"
            )
    return "\n".join(lines)

tier_s = [r for r in ranked if r["tier"] == "S"]
tier_a = [r for r in ranked if r["tier"] == "A"]
tier_b = [r for r in ranked if r["tier"] == "B"]
tier_c = [r for r in ranked if r["tier"] == "C"]
tier_d = [r for r in ranked if r["tier"] == "D"]

# Select top merged PRs cleanly (dedup/highlights + full collapsible)
merged_highlights = [
    ("tensorflow/tensorflow", "#117023", "https://github.com/tensorflow/tensorflow/pull/117023", "fix math_ops: use float64 for complex_abs in sign() to avoid underflow for small inputs"),
    ("Chuyu-Team/Dism-Multi-language", "#1185", "https://github.com/Chuyu-Team/Dism-Multi-language/pull/1185", "fix: correct 4 English typos in en.xml (issue #1184)"),
    ("openags/paper-search-mcp", "#85", "https://github.com/openags/paper-search-mcp/pull/85", "fix: replace bare except with except Exception in iacr.py"),
    ("openags/paper-search-mcp", "#72", "https://github.com/openags/paper-search-mcp/pull/72", "fix: handle None fieldsOfStudy in Semantic Scholar parser"),
    ("bugsink/bugsink", "#382", "https://github.com/bugsink/bugsink/pull/382", "fix: prevent module name overlap with version using break-words and flex-wrap"),
    ("kaanozhan/Frame", "#58", "https://github.com/kaanozhan/Frame/pull/58", "fix: XSS in markdown preview + plugin install command"),
    ("github/annotated-logger", "#141", "https://github.com/github/annotated-logger/pull/141", "fix: correct post_call TypeVar in annotate_logs overload + docstring typos"),
    ("thepowersgang/mrustc", "#413", "https://github.com/thepowersgang/mrustc/pull/413", "fix(scripts): use RuntimeError instead of bare string in demangle.py"),
    ("autokey/autokey", "#1168", "https://github.com/autokey/autokey/pull/1168", "fix: remove leftover debug print() calls in UnityLauncher.rebuild_menu"),
    ("multiformats/py-multihash", "#59", "https://github.com/multiformats/py-multihash/pull/59", "fix: correct broken format string in decode() TypeError message"),
    ("beeware/bugjar", "#36", "https://github.com/beeware/bugjar/pull/36", "fix: respect -p/--port option in both main.py and net.py"),
    ("projectdiscovery/utils", "#744", "https://github.com/projectdiscovery/utils/pull/744", "fix: use correct env var names in memguardian init"),
    ("vutran1710/PyrateLimiter", "#280", "https://github.com/vutran1710/PyrateLimiter/pull/280", "fix: add close() method to avoid ResourceWarning about unclosed transports"),
    ("HuangOwen/Awesome-LLM-Compression", "#196", "https://github.com/HuangOwen/Awesome-LLM-Compression/pull/196", "Add MAPLE (Structural MoE Compression Framework)"),
    ("inference-gateway/infer-action", "#100", "https://github.com/inference-gateway/infer-action/pull/100", "fix(recover): retry push after pull --rebase on non-fast-forward rejection"),
    ("rmartin16/qbittorrent-api", "#628", "https://github.com/rmartin16/qbittorrent-api/pull/628", "fix: correct copy-paste docstring error in rss_move_item"),
]

open_highlights = [
    ("microsoft/vscode", "#313804", "https://github.com/microsoft/vscode/pull/313804", "OPEN", "fix chat: skip fragment-only markdown links to avoid false 'File not found' warnings"),
    ("golang/tools", "#645", "https://github.com/golang/tools/pull/645", "OPEN", "gopls: prevent crash in ExtractToNewFile when bounds are invalid"),
    ("semgrep/semgrep", "#11670", "https://github.com/semgrep/semgrep/pull/11670", "OPEN", "Add Go SQL injection rule for GORM Raw + query.Get + fmt.Sprintf"),
    ("airbnb/lottie-web", "#3203", "https://github.com/airbnb/lottie-web/pull/3203", "OPEN", "fix: add null check for process in DataManager worker onmessage handler"),
    ("huggingface/lighteval", "#1236", "https://github.com/huggingface/lighteval/pull/1236", "OPEN", "fix: prevent IndexError in Doc.get_golds() for out-of-bounds gold_index"),
    ("nteract/papermill", "#879", "https://github.com/nteract/papermill/pull/879", "OPEN", "fix: parse parameter strings containing '='"),
    ("mozilla/bugbot", "#2901", "https://github.com/mozilla/bugbot/pull/2901", "OPEN", "fix: guard against KeyError in get_priority_change_date by using .get()"),
    ("ggml-org/llama.cpp", "#31894", "https://github.com/ggml-org/llama.cpp/discussions/31894", "SHOWCASE", "MAPLE Sub-5GB Gemma 4 26B & DeepSeek-V2-Lite In-VRAM Showcase Discussion"),
]

all_merged_rows = "\n".join(
    f"| {i} | [`{p['repo']}`](https://github.com/{p['repo']}) | [{p['number']}]({p['url']}) | {clean(p['title'])} |"
    for i, p in enumerate(merged_prs, 1)
)

md = f'''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/dossier-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/dossier-light.svg" />
  <img alt="Aman Sachan Technical Engineering Dossier" src="./assets/dossier-dark.svg" width="100%" />
</picture>

<p align="center">
  <a href="https://amsach.github.io/"><img src="https://img.shields.io/badge/Interactive%20Ranked%20Index-amsach.github.io-10B981?style=for-the-badge" alt="Interactive Ranked Index" /></a>
  <a href="https://amsach.github.io/maple/"><img src="https://img.shields.io/badge/MAPLE%20Research-amsach.github.io%2Fmaple-F59E0B?style=for-the-badge" alt="MAPLE Research Site" /></a>
  <a href="https://amsach.github.io/amsach-portfolio/"><img src="https://img.shields.io/badge/Terminal%20Portfolio-Neovim%20Edition-1E293B?style=for-the-badge" alt="Neovim Portfolio" /></a>
  <a href="https://huggingface.co/AmSach"><img src="https://img.shields.io/badge/HuggingFace-AmSach-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="HuggingFace" /></a>
  <a href="https://scholar.google.com/citations?user=dfgiWLYAAAAJ&hl=en"><img src="https://img.shields.io/badge/Google%20Scholar-Aman%20Sachan-4285F4?style=for-the-badge&logo=googlescholar&logoColor=white" alt="Google Scholar" /></a>
  <a href="https://doi.org/10.5281/zenodo.24344372"><img src="https://img.shields.io/badge/Zenodo%20DOI-10.5281%2Fzenodo.24344372-0284C7?style=for-the-badge" alt="Zenodo DOI" /></a>
</p>

Independent systems researcher and BBA (Business Analytics) scholar at IIFT Kakinada building sub-2-BPW MoE LLM compression (`MAPLE`), SIMD lossless range coders (`middleout-lattice`), C++20 low-latency trading engines, ROS2 autonomous navigation, and game-theoretic decision architectures.

This profile indexes and ranks **all {len(ranked)} non-fork repositories** ({sum(1 for r in ranked if not r['isPrivate'])} public, {sum(1 for r in ranked if r['isPrivate'])} private architectural summaries) plus **{len(merged_prs)} merged upstream open-source pull requests across {merged_repos} repositories** and **{len(open_prs)} active open PRs** on the deterministic **TCS-100 Rubric**. For searchable axis filters, interactive comparison charts, and per-repo breakdown drawers, open the full dossier at **[amsach.github.io](https://amsach.github.io/)**.

---

## TCS-100 Complexity & Soundness Rubric

Every non-fork repository is scored transparently across five engineering axes (`0 to 100`) verified from source trees, commit history, test harnesses, and empirical benchmarks:

| Axis | Weight | What It Measures |
|:---|:---:|:---|
| **Algorithmic & Mathematical Depth** | `30` | Custom entropy/range coding, tensor binary surgery, Neural ODEs, Causal ML, Level-k QRE, lock-free orderbooks, SLAM, DSP |
| **Systems & Architectural Surface** | `25` | C++20/CUDA/Win32, ROS2/Jetson latency constraints, Qt6 native apps, Redis/MCP agent kernels, WebGPU, Cloudflare Durable Objects |
| **Engineering Soundness & Rigor** | `25` | Unit/integration test suites, CI workflows, McNemar/Weissman/contamination ablations, strict API contracts, reproducibility |
| **Zero-Abstraction Independence** | `10` | Pure C++ or zero-dependency stdlib implementations avoiding opaque wrapper frameworks or cloud lock-in |
| **Validation, Scale & Maturity** | `10` | Iteration depth, GitHub stars, DOIs (Zenodo/Kaggle), published weights, live Vercel/desktop binaries |

**Tier Distribution across {len(ranked)} Repositories:** `S (85-100): {tier_counts['S']}` | `A (75-84): {tier_counts['A']}` | `B (60-74): {tier_counts['B']}` | `C (35-59): {tier_counts['C']}` | `D (0-34): {tier_counts['D']}`

---

## Tier S: Frontier Systems & Flagship Research (`#1 - #{len(tier_s)}`, Score 85-100)

{make_table(tier_s, include_why=True)}

---

## Upstream Open-Source Engineering ({len(merged_prs)} Merged PRs across {merged_repos} Repos)

Only verified **MERGED** pull requests are counted toward the merged ledger below. Open and closed upstream submissions are separated explicitly for epistemic accuracy.

### Highlighted Merged Upstream Contributions

| Upstream Repository | PR | Status | Engineering Fix |
|:---|:---:|:---:|:---|
''' + "\n".join(f"| [`{r}`](https://github.com/{r}) | [{num}]({u}) | `MERGED` | {t} |" for r, num, u, t in merged_highlights) + f'''

### Selected Active Open PRs & Community Showcases ({len(open_prs)} Open Upstream PRs)

| Upstream Repository | Ref | Status | Engineering Contribution |
|:---|:---:|:---:|:---|
''' + "\n".join(f"| [`{r}`](https://github.com/{r}) | [{num}]({u}) | `{st}` | {t} |" for r, num, u, st, t in open_highlights) + f'''

<details>
<summary><strong>Expand Full Ledger of All {len(merged_prs)} Merged Upstream PRs</strong></summary>

| # | Upstream Repository | PR | Title |
|:---:|:---|:---:|:---|
{all_merged_rows}

</details>

---

## Tier A: Deep Engineering Cores, Protocols & Products (`#{tier_a[0]['rank']} - #{tier_a[-1]['rank']}`, {len(tier_a)} Repositories, Score 75-84)

{make_table(tier_a, include_why=False)}

---

## Complete Ranked Archive (`#{tier_b[0]['rank']} - #123`: Tiers B, C & D)

<details>
<summary><strong>Tier B: Focused Utilities, Simulators & Domain Tools (#{tier_b[0]['rank']} - #{tier_b[-1]['rank']}, {len(tier_b)} Repositories, Score 60-74)</strong></summary>

{make_table(tier_b, include_why=False)}

</details>

<details>
<summary><strong>Tier C: Split Microservices, Archived Milestones & Staging Branches (#{tier_c[0]['rank']} - #{tier_c[-1]['rank']}, {len(tier_c)} Repositories, Score 35-59)</strong></summary>

{make_table(tier_c, include_why=False)}

</details>

<details>
<summary><strong>Tier D: Test Fixtures & Empty Repository Stubs (#{tier_d[0]['rank']} - #{tier_d[-1]['rank']}, {len(tier_d)} Repositories, Score 0-34)</strong></summary>

{make_table(tier_d, include_why=False)}

</details>

---

## Connect & Research Profiles

| Platform | Handle / Endpoint |
|:---|:---|
| **Flagship Ranked Homepage** | [amsach.github.io](https://amsach.github.io/) |
| **MAPLE Research Monograph** | [amsach.github.io/maple](https://amsach.github.io/maple/) |
| **Neovim Terminal Portfolio** | [amsach.github.io/amsach-portfolio](https://amsach.github.io/amsach-portfolio/) |
| **HuggingFace Open Weights** | [huggingface.co/AmSach](https://huggingface.co/AmSach) |
| **Google Scholar** | [Aman Sachan](https://scholar.google.com/citations?user=dfgiWLYAAAAJ&hl=en) |
| **Zenodo Preprint DOI** | [10.5281/zenodo.24344372](https://doi.org/10.5281/zenodo.24344372) |
| **Kaggle** | [kaggle.com/amansachan](https://kaggle.com/amansachan) |
| **LinkedIn** | [linkedin.com/in/theamansachan](https://www.linkedin.com/in/theamansachan) |
| **Instagram** | [@i.amsach](https://www.instagram.com/i.amsach) |
| **Direct Email** | [amansachan92905@gmail.com](mailto:amansachan92905@gmail.com) |
'''

# Sanity check: NO em dashes or en dashes anywhere in README.md or SVGs!
for check_name, content in [
    ("README.md", md),
    ("dossier-dark.svg", (ASSETS / "dossier-dark.svg").read_text(encoding="utf-8")),
    ("dossier-light.svg", (ASSETS / "dossier-light.svg").read_text(encoding="utf-8")),
]:
    assert "\u2014" not in content and "\u2013" not in content, f"Dash found in {check_name}!"

(OUT_ROOT / "README.md").write_text(md, encoding="utf-8")
print(f"Wrote {OUT_ROOT / 'README.md'} ({len(md)} bytes) and dual-theme SVG assets cleanly!")
