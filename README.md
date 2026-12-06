<picture>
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

This profile indexes and ranks **all 123 non-fork repositories** (118 public, 5 private architectural summaries) plus **59 merged upstream open-source pull requests across 53 repositories** and **65 active open PRs** on the deterministic **TCS-100 Rubric**. For searchable axis filters, interactive comparison charts, and per-repo breakdown drawers, open the full dossier at **[amsach.github.io](https://amsach.github.io/)**.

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

**Tier Distribution across 123 Repositories:** `S (85-100): 17` | `A (75-84): 33` | `B (60-74): 50` | `C (35-59): 18` | `D (0-34): 5`

---

## Tier S: Frontier Systems & Flagship Research (`#1 - #17`, Score 85-100)

| Rank | Score | Repository | Domain | Stack | Engineering Architecture & Verified Evidence |
|:---:|:---:|:---|:---|:---:|:---|
| **#1** | `100` (S) | [**maple**](https://github.com/AmSach/maple) | AI & Model Compression | `Python` | 65 stars | Zenodo + Kaggle DOIs | Show HN #50463281 | llama.cpp #31894. Manifold-Activated Pruning of Latent Experts for MoE LLMs. Profiles forward-pass router activations and physically slices GGUF tensor rows so Gemma 4 26B (4.75 GB), DeepSeek-Coder-V2-Lite (4.83 GB), Inkling 2 Mini (4.85 GB), and Qwen4-35B-A3B run in 6 GB laptop VRAM at 41.5 to 101.0 tok/s. |
| **#2** | `96` (S) | [**middleout-lattice**](https://github.com/AmSach/middleout-lattice) ([Live](https://middleout-lattice-mocha.vercel.app)) | Low-Level C++, Graphics & Engines | `C++` | C++ Engine | Weissman 7.18 on 3D meshes | 142.8 MB/s enc / 378.7 MB/s dec. Hybrid SIMD-accelerated context-mixing lossless compressor with WaveRC-2 dual-lane division-free range coding and Linear SA-IS suffix sorting. Beats Zstd L22, Brotli L11, Bzip2, and LZMA across text, binaries, and 3D float meshes. |
| **#3** | `95` (S) | [**qwen4-maple**](https://github.com/AmSach/qwen4-maple) | AI & Model Compression | `Python` | 256->128/88 Experts | 0-Contamination Audited | 75.0% MMLU / 94.0% ARC-C. MAPLE sub-8 GB and sub-6 GB pruning for 40-layer Qwen4-35B-A3B with Engram Per-Layer Embeddings. Streams the 11.52 GB PLE shard via mmap while running pruned trunks on a 6 GB RTX 4050 with zero 8-gram test contamination. |
| **#4** | `93` (S) | **bais-a1-a2-engine** *(Private)* | Quantitative Finance & Causal ML | `Python` | Private Engine | PyTorch PLRTabResNet + Mamba-Hawkes + CausalForestDML | 14 Datasets. Leak-free multi-stage B2B decision engine combining 2-hop APPNP OrgPowerNet and Heider balance-theory graphs, Selective Mamba-CfC + Neural Hawkes intent survival, and EconML CausalForestDML / DR-Learner / R-Learner policy trees. |
| **#5** | `92` (S) | **middleout-lattice-internal** *(Private)* | Low-Level C++, Graphics & Engines | `C++` | Private R&D | 1.04 MB C++ + CMake | SIMD WaveRC-2 + Neural Weight Codec. Internal R&D core for Middleout-Lattice targeting ML model weights, JSON, and binary archives with SIMD vectorization, CMake builds, and automated production benchmark leaderboards. |
| **#6** | `92` (S) | **buyer-acquisition-suite** *(Private)* | Quantitative Finance & Causal ML | `Python` | Private Suite | 50 Algorithms / 8 Modules | FastAPI + Docker + Verification Harness. Multiplayer B2B revenue game-theory suite organizing 50 algorithms across committee IRL, Level-k QRE competitor simulation, Kamenica-Gentzkow Bayesian persuasion, DP-SGD federated learning, Thompson Whittle bandits, and bitemporal XBRL provenance. |
| **#7** | `91` (S) | [**decision-analytics-engine**](https://github.com/AmSach/decision-analytics-engine) | Quantitative Finance & Causal ML | `Python` | CI Verified | 51 Passed Tests | PySide6 Qt6 + Standalone EXE | 20+ Econometric Engines. Boardroom decision workbench combining Double ML elasticity, Level-k QRE pricing defense, Ostrom commons CAC kill-gates, Perron-Frobenius attribution, Abadie synthetic control, Markowitz QP, and Cholesky CFaR on a reactive PySide6 spreadsheet and DAG canvas. |
| **#8** | `90` (S) | [**latency-engine**](https://github.com/AmSach/latency-engine) | Quantitative Finance & Causal ML | `Python` | C++20 + CMake + AsyncIO | Lockless Ring Buffers | L2 Slippage Model. Hybrid C++20 and AsyncIO Python statistical arbitrage engine executing zero-allocation orderbook calculations over lock-free ring buffers for triangular arbitrage and delta-neutral perpetual funding capture. |
| **#9** | `89` (S) | [**voxelnav**](https://github.com/AmSach/voxelnav) | Autonomous Robotics, Embedded & DSP | `C++` | 26 stars | C++ + ROS2 + CMake | <100ms Jetson Nano Latency. Real-time semantic 3D voxel mapping plugin for ROS2 autonomous robots, converting depth and LiDAR point clouds into Nav2 costmaps within a 100ms edge latency budget on Jetson Nano. |
| **#10** | `89` (S) | [**alphadesk-quant**](https://github.com/AmSach/alphadesk-quant) | Quantitative Finance & Causal ML | `Python` | PySide6 Qt6 + Custom C++ fast_quant.dll + PyTorch DQN | US & NSE/BSE. Quantitative workstation uniting a native C++ pricing library, PyTorch DQN and intraday actor-critic checkpoints, SEC Form 4 and NSE insider cluster radar, Whisper + FinBERT earnings-call stress scorer, Black-Scholes Greeks, and walk-forward validation. |
| **#11** | `88` (S) | [**CMF-Infinity**](https://github.com/AmSach/CMF-Infinity) | AI & Model Compression | `Python` | 148 Commits | PyTorch + C++/CUDA Extension | Paper + LaTeX Draft. Continuous Meaning Field experimental language architecture replacing quadratic attention with dilated temporal CNN context encoders and adaptive Neural ODE latent trajectory integration (dz/dt = F_theta(z, c, t)). |
| **#12** | `87` (S) | [**excel-node-engine**](https://github.com/AmSach/excel-node-engine) | Quantitative Finance & Causal ML | `Python` | PySide6 Qt6 | Virtualized Grid + Visual DAG Pipeline | Standalone EXE. Native Qt6 node-spreadsheet engine fusing a virtualized Excel grid with an interactive topological DAG execution canvas and 10 embedded quantitative decision models. |
| **#13** | `86` (S) | [**sos**](https://github.com/AmSach/sos) ([Live](https://mumega.com/labs/sos)) | Full-Stack Products, Agents & Infra | `Python` | 65 Commits | 39MB Multi-Runtime Agent OS | MCP + Redis Bus + Python/TS. Sovereign Operating System: local-first coordination kernel enabling heterogeneous AI runtimes to share authenticated MCP tools, a Redis message bus, agent inboxes, task queues, and wake hooks. |
| **#14** | `86` (S) | [**attempt-3d-engine**](https://github.com/AmSach/attempt-3d-engine) | Low-Level C++, Graphics & Engines | `C++` | Pure C++ | 400KB Standalone EXE | Zero External Frameworks. From-scratch 3D software rasterizer and zombie survival FPS in raw Win32/C++ featuring perspective texture mapping, Z-buffering, Wavefront OBJ loading, vehicle suspension physics, AI state machines, and 3D spatial audio. |
| **#15** | `85` (S) | [**kvquant**](https://github.com/AmSach/kvquant) | AI & Model Compression | `Python` | 7 stars | Drop-In KV Cache Quantization | Tested Python Package. Drop-in key/value tensor cache compressor enabling extended context windows for local LLM inference on consumer memory budgets without exploding host RAM. |
| **#16** | `85` (S) | [**GhostPilot**](https://github.com/AmSach/GhostPilot) | Autonomous Robotics, Embedded & DSP | `Python` | 6 stars | ROS2 + VINS-Mono SLAM + Nav2 + LLM Mission Parser. Visual-inertial SLAM and agentic mission-parsing navigation stack enabling autonomous indoor and jammed-airspace drone flight without GPS fixes, complete with mock ROS2 test simulator and technical paper. |
| **#17** | `85` (S) | [**kernelweave**](https://github.com/AmSach/kernelweave) ([Live](https://amansachan.github.io/kernelweave)) | AI & Model Compression | `Python` | 121 Commits | Zero-Dep Core | Trace-to-Kernel Compiler + LaTeX Paper. Neuro-symbolic skill compiler that captures repeated LLM agent execution traces, distills typed preconditions/postconditions into verified routing kernels, and enforces regression gates against hallucination. |

---

## Upstream Open-Source Engineering (59 Merged PRs across 53 Repos)

Only verified **MERGED** pull requests are counted toward the merged ledger below. Open and closed upstream submissions are separated explicitly for epistemic accuracy.

### Highlighted Merged Upstream Contributions

| Upstream Repository | PR | Status | Engineering Fix |
|:---|:---:|:---:|:---|
| [`tensorflow/tensorflow`](https://github.com/tensorflow/tensorflow) | [#117023](https://github.com/tensorflow/tensorflow/pull/117023) | `MERGED` | fix math_ops: use float64 for complex_abs in sign() to avoid underflow for small inputs |
| [`Chuyu-Team/Dism-Multi-language`](https://github.com/Chuyu-Team/Dism-Multi-language) | [#1185](https://github.com/Chuyu-Team/Dism-Multi-language/pull/1185) | `MERGED` | fix: correct 4 English typos in en.xml (issue #1184) |
| [`openags/paper-search-mcp`](https://github.com/openags/paper-search-mcp) | [#85](https://github.com/openags/paper-search-mcp/pull/85) | `MERGED` | fix: replace bare except with except Exception in iacr.py |
| [`openags/paper-search-mcp`](https://github.com/openags/paper-search-mcp) | [#72](https://github.com/openags/paper-search-mcp/pull/72) | `MERGED` | fix: handle None fieldsOfStudy in Semantic Scholar parser |
| [`bugsink/bugsink`](https://github.com/bugsink/bugsink) | [#382](https://github.com/bugsink/bugsink/pull/382) | `MERGED` | fix: prevent module name overlap with version using break-words and flex-wrap |
| [`kaanozhan/Frame`](https://github.com/kaanozhan/Frame) | [#58](https://github.com/kaanozhan/Frame/pull/58) | `MERGED` | fix: XSS in markdown preview + plugin install command |
| [`github/annotated-logger`](https://github.com/github/annotated-logger) | [#141](https://github.com/github/annotated-logger/pull/141) | `MERGED` | fix: correct post_call TypeVar in annotate_logs overload + docstring typos |
| [`thepowersgang/mrustc`](https://github.com/thepowersgang/mrustc) | [#413](https://github.com/thepowersgang/mrustc/pull/413) | `MERGED` | fix(scripts): use RuntimeError instead of bare string in demangle.py |
| [`autokey/autokey`](https://github.com/autokey/autokey) | [#1168](https://github.com/autokey/autokey/pull/1168) | `MERGED` | fix: remove leftover debug print() calls in UnityLauncher.rebuild_menu |
| [`multiformats/py-multihash`](https://github.com/multiformats/py-multihash) | [#59](https://github.com/multiformats/py-multihash/pull/59) | `MERGED` | fix: correct broken format string in decode() TypeError message |
| [`beeware/bugjar`](https://github.com/beeware/bugjar) | [#36](https://github.com/beeware/bugjar/pull/36) | `MERGED` | fix: respect -p/--port option in both main.py and net.py |
| [`projectdiscovery/utils`](https://github.com/projectdiscovery/utils) | [#744](https://github.com/projectdiscovery/utils/pull/744) | `MERGED` | fix: use correct env var names in memguardian init |
| [`vutran1710/PyrateLimiter`](https://github.com/vutran1710/PyrateLimiter) | [#280](https://github.com/vutran1710/PyrateLimiter/pull/280) | `MERGED` | fix: add close() method to avoid ResourceWarning about unclosed transports |
| [`HuangOwen/Awesome-LLM-Compression`](https://github.com/HuangOwen/Awesome-LLM-Compression) | [#196](https://github.com/HuangOwen/Awesome-LLM-Compression/pull/196) | `MERGED` | Add MAPLE (Structural MoE Compression Framework) |
| [`inference-gateway/infer-action`](https://github.com/inference-gateway/infer-action) | [#100](https://github.com/inference-gateway/infer-action/pull/100) | `MERGED` | fix(recover): retry push after pull --rebase on non-fast-forward rejection |
| [`rmartin16/qbittorrent-api`](https://github.com/rmartin16/qbittorrent-api) | [#628](https://github.com/rmartin16/qbittorrent-api/pull/628) | `MERGED` | fix: correct copy-paste docstring error in rss_move_item |

### Selected Active Open PRs & Community Showcases (65 Open Upstream PRs)

| Upstream Repository | Ref | Status | Engineering Contribution |
|:---|:---:|:---:|:---|
| [`microsoft/vscode`](https://github.com/microsoft/vscode) | [#313804](https://github.com/microsoft/vscode/pull/313804) | `OPEN` | fix chat: skip fragment-only markdown links to avoid false 'File not found' warnings |
| [`golang/tools`](https://github.com/golang/tools) | [#645](https://github.com/golang/tools/pull/645) | `OPEN` | gopls: prevent crash in ExtractToNewFile when bounds are invalid |
| [`semgrep/semgrep`](https://github.com/semgrep/semgrep) | [#11670](https://github.com/semgrep/semgrep/pull/11670) | `OPEN` | Add Go SQL injection rule for GORM Raw + query.Get + fmt.Sprintf |
| [`airbnb/lottie-web`](https://github.com/airbnb/lottie-web) | [#3203](https://github.com/airbnb/lottie-web/pull/3203) | `OPEN` | fix: add null check for process in DataManager worker onmessage handler |
| [`huggingface/lighteval`](https://github.com/huggingface/lighteval) | [#1236](https://github.com/huggingface/lighteval/pull/1236) | `OPEN` | fix: prevent IndexError in Doc.get_golds() for out-of-bounds gold_index |
| [`nteract/papermill`](https://github.com/nteract/papermill) | [#879](https://github.com/nteract/papermill/pull/879) | `OPEN` | fix: parse parameter strings containing '=' |
| [`mozilla/bugbot`](https://github.com/mozilla/bugbot) | [#2901](https://github.com/mozilla/bugbot/pull/2901) | `OPEN` | fix: guard against KeyError in get_priority_change_date by using .get() |
| [`ggml-org/llama.cpp`](https://github.com/ggml-org/llama.cpp) | [#31894](https://github.com/ggml-org/llama.cpp/discussions/31894) | `SHOWCASE` | MAPLE Sub-5GB Gemma 4 26B & DeepSeek-V2-Lite In-VRAM Showcase Discussion |

<details>
<summary><strong>Expand Full Ledger of All 59 Merged Upstream PRs</strong></summary>

| # | Upstream Repository | PR | Title |
|:---:|:---|:---:|:---|
| 1 | [`HuangOwen/Awesome-LLM-Compression`](https://github.com/HuangOwen/Awesome-LLM-Compression) | [196](https://github.com/HuangOwen/Awesome-LLM-Compression/pull/196) | Add MAPLE (Structural MoE Compression Framework) |
| 2 | [`xcc-zach/xtalk`](https://github.com/xcc-zach/xtalk) | [67](https://github.com/xcc-zach/xtalk/pull/67) | fix: use modern Starlette TemplateResponse signature in sample app |
| 3 | [`multiformats/py-multihash`](https://github.com/multiformats/py-multihash) | [59](https://github.com/multiformats/py-multihash/pull/59) | fix: correct broken format string in decode() TypeError message |
| 4 | [`LunchBox951/Plex-Management`](https://github.com/LunchBox951/Plex-Management) | [20](https://github.com/LunchBox951/Plex-Management/pull/20) | fix(grab): reset stale progress and seed_ratio when reusing a terminal row (closes #16) |
| 5 | [`autokey/autokey`](https://github.com/autokey/autokey) | [1168](https://github.com/autokey/autokey/pull/1168) | fix: remove leftover debug print() calls in UnityLauncher.rebuild_menu |
| 6 | [`ryanfroese/homebridge-smartcielo`](https://github.com/ryanfroese/homebridge-smartcielo) | [11](https://github.com/ryanfroese/homebridge-smartcielo/pull/11) | fix: prevent UnhandledPromiseRejection from crashing the child bridge (#10) |
| 7 | [`jweber93/tv-calibration`](https://github.com/jweber93/tv-calibration) | [356](https://github.com/jweber93/tv-calibration/pull/356) | fix: show every predicted setting's reason and collapse AI Assistant by default |
| 8 | [`brufino/paint_by_numbers`](https://github.com/brufino/paint_by_numbers) | [2](https://github.com/brufino/paint_by_numbers/pull/2) | fix: convert set to list before random.sample in segmentation loop |
| 9 | [`AkashNegi1/CreatorLensAI`](https://github.com/AkashNegi1/CreatorLensAI) | [5](https://github.com/AkashNegi1/CreatorLensAI/pull/5) | fix(rag): tolerate LLM citation drift in parseChunkCitations |
| 10 | [`Saigesp/json-translate`](https://github.com/Saigesp/json-translate) | [42](https://github.com/Saigesp/json-translate/pull/42) | fix: correct specifig typo to specific in docstrings |
| 11 | [`Adya84/ha-world-cup-2026`](https://github.com/Adya84/ha-world-cup-2026) | [81](https://github.com/Adya84/ha-world-cup-2026/pull/81) | fix(coordinator): update met.no User-Agent to current manifest version |
| 12 | [`cneud/alto-tools`](https://github.com/cneud/alto-tools) | [31](https://github.com/cneud/alto-tools/pull/31) | fix: handle ET.ParseError and unknown namespace in alto_parse |
| 13 | [`danielfm/pybreaker`](https://github.com/danielfm/pybreaker) | [106](https://github.com/danielfm/pybreaker/pull/106) | fix: replace Python 2 print statement with print() in README |
| 14 | [`Adya84/ha-world-cup-2026`](https://github.com/Adya84/ha-world-cup-2026) | [78](https://github.com/Adya84/ha-world-cup-2026/pull/78) | fix(sensor): handle missing/None score dict in full_time_score |
| 15 | [`github/annotated-logger`](https://github.com/github/annotated-logger) | [141](https://github.com/github/annotated-logger/pull/141) | fix: correct post_call TypeVar in annotate_logs overload + docstring typos |
| 16 | [`sulthonzh/git-bulk`](https://github.com/sulthonzh/git-bulk) | [8](https://github.com/sulthonzh/git-bulk/pull/8) | fix: include root directory itself in repo discovery |
| 17 | [`Young-TW/yush`](https://github.com/Young-TW/yush) | [48](https://github.com/Young-TW/yush/pull/48) | fix(shell): decode waitpid() status in exec_file (issue #40) |
| 18 | [`dwdyer/familytree`](https://github.com/dwdyer/familytree) | [72](https://github.com/dwdyer/familytree/pull/72) | fix: replace print(e) with logger.exception in Location.save |
| 19 | [`thepowersgang/mrustc`](https://github.com/thepowersgang/mrustc) | [413](https://github.com/thepowersgang/mrustc/pull/413) | fix(scripts): use RuntimeError instead of bare string in demangle.py |
| 20 | [`inference-gateway/infer-action`](https://github.com/inference-gateway/infer-action) | [100](https://github.com/inference-gateway/infer-action/pull/100) | fix(recover): retry push after pull --rebase on non-fast-forward rejection |
| 21 | [`Saigesp/json-translate`](https://github.com/Saigesp/json-translate) | [41](https://github.com/Saigesp/json-translate/pull/41) | fix: rename DEELP_SUPPORTED_LANGS typo to DEEPL_SUPPORTED_LANGS |
| 22 | [`juanmanueldaza/linkedin2md`](https://github.com/juanmanueldaza/linkedin2md) | [44](https://github.com/juanmanueldaza/linkedin2md/pull/44) | fix: escape pipe and newline in markdown table cells (#40) |
| 23 | [`KTS-o7/better_bing_image_downloader`](https://github.com/KTS-o7/better_bing_image_downloader) | [35](https://github.com/KTS-o7/better_bing_image_downloader/pull/35) | fix: include manifest_path in Result.__repr__ (issue #34) |
| 24 | [`toolsforexperiments/instrumentserver`](https://github.com/toolsforexperiments/instrumentserver) | [142](https://github.com/toolsforexperiments/instrumentserver/pull/142) | fix: raise descriptive error for empty/comments-only config files (#139) |
| 25 | [`bajankristof/nedb-promises`](https://github.com/bajankristof/nedb-promises) | [81](https://github.com/bajankristof/nedb-promises/pull/81) | fix: reference correct local variable in Cursor TypeError message |
| 26 | [`rmartin16/qbittorrent-api`](https://github.com/rmartin16/qbittorrent-api) | [628](https://github.com/rmartin16/qbittorrent-api/pull/628) | fix: correct copy-paste docstring error in rss_move_item |
| 27 | [`blaspat/hermes-node-plugin`](https://github.com/blaspat/hermes-node-plugin) | [22](https://github.com/blaspat/hermes-node-plugin/pull/22) | fix: TokenStore.validate() leaks OSError from best-effort last_used_at write |
| 28 | [`TheDeathDragon/LiveTranslate`](https://github.com/TheDeathDragon/LiveTranslate) | [22](https://github.com/TheDeathDragon/LiveTranslate/pull/22) | fix: validate existing venv before reusing it (issue #18) |
| 29 | [`TobiasGlaubach/pydocmaker`](https://github.com/TobiasGlaubach/pydocmaker) | [11](https://github.com/TobiasGlaubach/pydocmaker/pull/11) | fix: pass merged template_params to backend renderers in to_html and to_tex |
| 30 | [`rmartin16/qbittorrent-api`](https://github.com/rmartin16/qbittorrent-api) | [627](https://github.com/rmartin16/qbittorrent-api/pull/627) | fix: correct syntax errors in code examples in behavior&configuration.rst |
| 31 | [`catull/calendariale`](https://github.com/catull/calendariale) | [672](https://github.com/catull/calendariale/pull/672) | fix: correct htts typos to https in package.json URLs |
| 32 | [`openags/paper-search-mcp`](https://github.com/openags/paper-search-mcp) | [85](https://github.com/openags/paper-search-mcp/pull/85) | fix: replace bare except: with except Exception: in iacr.py |
| 33 | [`briehq/brie-extension`](https://github.com/briehq/brie-extension) | [289](https://github.com/briehq/brie-extension/pull/289) | fix: remove debug console.log from rewind-player |
| 34 | [`aikitori/node-red-contrib-energy-charts`](https://github.com/aikitori/node-red-contrib-energy-charts) | [2](https://github.com/aikitori/node-red-contrib-energy-charts/pull/2) | fix: ReferenceError in catch block when error response is undefined |
| 35 | [`aditiraj2006/KrishiSetu`](https://github.com/aditiraj2006/KrishiSetu) | [126](https://github.com/aditiraj2006/KrishiSetu/pull/126) | fix: add null safety checks for firebaseUser.email |
| 36 | [`Suhani1234-5/TourEase`](https://github.com/Suhani1234-5/TourEase) | [430](https://github.com/Suhani1234-5/TourEase/pull/430) | fix: add auth middleware and ownership checks to review API routes |
| 37 | [`zzarcon/default-passive-events`](https://github.com/zzarcon/default-passive-events) | [62](https://github.com/zzarcon/default-passive-events/pull/62) | fix: correct typo 'animationiteratio' → 'animationiteration' |
| 38 | [`ByteJoseph/wormhole`](https://github.com/ByteJoseph/wormhole) | [2](https://github.com/ByteJoseph/wormhole/pull/2) | fix: correct typo 'recieve' to 'receive' in README |
| 39 | [`moehrem/DiveraControl`](https://github.com/moehrem/DiveraControl) | [129](https://github.com/moehrem/DiveraControl/pull/129) | fix: handle dict sorting in _get_alarm_data to prevent KeyError |
| 40 | [`stravo1/obsidian-gdrive-sync`](https://github.com/stravo1/obsidian-gdrive-sync) | [100](https://github.com/stravo1/obsidian-gdrive-sync/pull/100) | fix: remove debug console.log statements from main.ts |
| 41 | [`voc0der/ytdl-material`](https://github.com/voc0der/ytdl-material) | [236](https://github.com/voc0der/ytdl-material/pull/236) | fix: correct null check logic in Telegram request handler |
| 42 | [`wustho/epr`](https://github.com/wustho/epr) | [70](https://github.com/wustho/epr/pull/70) | fix: use raw strings for regex patterns with escaped brackets |
| 43 | [`MakiDevelop/VirtualMe`](https://github.com/MakiDevelop/VirtualMe) | [4](https://github.com/MakiDevelop/VirtualMe/pull/4) | fix: count unique source questions for triangulation, not turns |
| 44 | [`openags/paper-search-mcp`](https://github.com/openags/paper-search-mcp) | [72](https://github.com/openags/paper-search-mcp/pull/72) | fix: handle None fieldsOfStudy in Semantic Scholar parser |
| 45 | [`beeware/bugjar`](https://github.com/beeware/bugjar) | [36](https://github.com/beeware/bugjar/pull/36) | fix: respect -p/--port option in both main.py and net.py |
| 46 | [`nautobot/nautobot-app-ssot`](https://github.com/nautobot/nautobot-app-ssot) | [1202](https://github.com/nautobot/nautobot-app-ssot/pull/1202) | fix(infoblox): pass *args **kwargs cleanly to super().run() to avoid TypeError |
| 47 | [`projectdiscovery/utils`](https://github.com/projectdiscovery/utils) | [744](https://github.com/projectdiscovery/utils/pull/744) | fix: use correct env var names in memguardian init |
| 48 | [`bugsink/bugsink`](https://github.com/bugsink/bugsink) | [382](https://github.com/bugsink/bugsink/pull/382) | fix: prevent module name overlap with version using break-words and flex-wrap |
| 49 | [`Troptrap/MoneyPrinter-Enhanced`](https://github.com/Troptrap/MoneyPrinter-Enhanced) | [41](https://github.com/Troptrap/MoneyPrinter-Enhanced/pull/41) | fix docker: use bookworm instead of deprecated buster base image |
| 50 | [`Troptrap/MoneyPrinter-Enhanced`](https://github.com/Troptrap/MoneyPrinter-Enhanced) | [40](https://github.com/Troptrap/MoneyPrinter-Enhanced/pull/40) | fix: convert exception to string before colored() in search.py |
| 51 | [`vutran1710/PyrateLimiter`](https://github.com/vutran1710/PyrateLimiter) | [280](https://github.com/vutran1710/PyrateLimiter/pull/280) | fix: add close() method to avoid ResourceWarning about unclosed transports |
| 52 | [`dscalzi/HeliosLauncher`](https://github.com/dscalzi/HeliosLauncher) | [395](https://github.com/dscalzi/HeliosLauncher/pull/395) | fix: correct operator precedence in _resolveModuleLibraries |
| 53 | [`whiteout-project/bot`](https://github.com/whiteout-project/bot) | [88](https://github.com/whiteout-project/bot/pull/88) | fix: replace bare except clauses with except Exception |
| 54 | [`Troptrap/MoneyPrinter-Enhanced`](https://github.com/Troptrap/MoneyPrinter-Enhanced) | [38](https://github.com/Troptrap/MoneyPrinter-Enhanced/pull/38) | fix: remove duplicate API call in generate_metadata |
| 55 | [`franc6/ics_calendar`](https://github.com/franc6/ics_calendar) | [272](https://github.com/franc6/ics_calendar/pull/272) | fix: replace bare except with except Exception |
| 56 | [`azat-io/todoctor`](https://github.com/azat-io/todoctor) | [8](https://github.com/azat-io/todoctor/pull/8) | fix: replace unwrap() calls with proper error handling in collect_todo_history |
| 57 | [`kaanozhan/Frame`](https://github.com/kaanozhan/Frame) | [58](https://github.com/kaanozhan/Frame/pull/58) | fix: XSS in markdown preview + plugin install command |
| 58 | [`tensorflow/tensorflow`](https://github.com/tensorflow/tensorflow) | [117023](https://github.com/tensorflow/tensorflow/pull/117023) | fix math_ops: use float64 for complex_abs in sign() to avoid underflow for small inputs |
| 59 | [`Chuyu-Team/Dism-Multi-language`](https://github.com/Chuyu-Team/Dism-Multi-language) | [1185](https://github.com/Chuyu-Team/Dism-Multi-language/pull/1185) | fix: correct 4 English typos in en.xml (issue #1184) |

</details>

---

## Tier A: Deep Engineering Cores, Protocols & Products (`#18 - #50`, 33 Repositories, Score 75-84)

| Rank | Score | Repository | Domain | Stack | Architectural Summary |
|:---:|:---:|:---|:---|:---:|:---|
| **#18** | `83` | [**SignalHop**](https://github.com/AmSach/SignalHop) | Autonomous Robotics, Embedded & DSP | `Python` | 37 Commits | Arduino C++ + 20 Physics/TDMA/FEC Acoustic Simulators - Full-stack physical-layer communication simulator and embedded C++ pipeline modeling real acoustic channel impairments. |
| **#19** | `83` | [**munchkin-ai**](https://github.com/AmSach/munchkin-ai) | Full-Stack Products, Agents & Infra | `Python` | 1.22MB Python | Windows COM UI Automation + Differential Psyche + AdamW - Deep OS-level desktop automation combined with dynamical-system state modeling and asynchronous local self-training. |
| **#20** | `82` | [**bitforge**](https://github.com/AmSach/bitforge) ([Live](https://github.com/AmSach/bitforge)) | AI & Model Compression | `Python` | 2 stars | Low-Bit Packing + Context Trimming + Block Pruning for MCUs - Clean pyproject package combining three orthogonal model-shrinking passes with unit test verification. |
| **#21** | `82` | [**neuro-discovery**](https://github.com/AmSach/neuro-discovery) | Full-Stack Products, Agents & Infra | `Python` | OpenAlex + arXiv Ingestion | NetworkX SRO Knowledge Graph | Contradiction Engine - Implements structured graph topology mining, multi-role adversarial falsification checks, and containerized reproducibility. |
| **#22** | `81` | [**Lingua**](https://github.com/AmSach/Lingua) ([Live](https://linguanow.vercel.app)) | Full-Stack Products, Agents & Infra | `HTML` | Live Vercel App | Single-File 218KB HTML | WASM OCR Pool + 10-Provider Cascade - Solves multi-column document reconstruction and complex-script shaping entirely client-side inside a single zero-server artifact. |
| **#23** | `81` | [**neumann**](https://github.com/AmSach/neumann) | AI & Model Compression | `HTML` | 48 Commits | Deterministic Symbolic Control Kernel | SPEC + Graphify - 48-commit codebase backed by formal specification, Graphify structural graphs, and Python test harness. |
| **#24** | `80` | [**nexus**](https://github.com/AmSach/nexus) ([Live](https://osnexus.vercel.app)) | Security, Sandboxing & OSINT | `JavaScript` | 91 Commits | 2.85MB JS/TS | Live at osnexus.vercel.app - 91-commit architecture handling multi-source signal ingestion, entity correlation, and dense interactive visualization. |
| **#25** | `80` | [**pr-pilot**](https://github.com/AmSach/pr-pilot) ([Live](https://tcconnally.github.io/pr-pilot)) | Full-Stack Products, Agents & Infra | `Python` | 38 Commits | 5-Agent Review Chain | CI + Claims Audit + Docker - Separates patch synthesis from adversarial verification and deterministic test gating inside a 38-commit production pipeline. |
| **#26** | `80` | [**hyperscale-ai**](https://github.com/AmSach/hyperscale-ai) | AI & Model Compression | `Python` | HAT-GAN + SD ControlNet Frequency Separation + GFPGAN | Dynamic 6GB Tiling - Original pipeline reordering and low/high-frequency separation prevents generative color drift while cutting 4x-8x upscale runtime 10x. |
| **#27** | `79` | [**agadahealth**](https://github.com/AmSach/agadahealth) ([Live](https://agadahealth.vercel.app)) | Full-Stack Products, Agents & Infra | `JavaScript` | 113 Commits | Live at agadahealth.vercel.app | Medicine OCR + Bioequivalence - 113 commits delivering production client/API verification, drug salt normalization, and real-world price-transparency lookups. |
| **#28** | `79` | [**diplomatic-embeddings**](https://github.com/AmSach/diplomatic-embeddings) | Full-Stack Products, Agents & Infra | `Python` | Python + Electron + SQLite (10k+ Nodes) + Cytoscape Network Graph - Combines multi-threaded treaty ingestion, stance extraction, vector indexing, and cross-platform Electron/Cytoscape rendering. |
| **#29** | `78` | [**stegachirp**](https://github.com/AmSach/stegachirp) | Autonomous Robotics, Embedded & DSP | `Python` | 3 stars | Pure Stdlib Python | >19.5 kHz Ultrasonic FSK Audio Modem - Pure-stdlib signal synthesis, matched filtering, and framing modulation verified by automated round-trip tests. |
| **#30** | `78` | [**party-sync**](https://github.com/AmSach/party-sync) ([Live](https://party-sync-kappa.vercel.app)) | Full-Stack Products, Agents & Infra | `JavaScript` | 40 Commits | Live at party-sync-kappa.vercel.app | Multi-Device Audio Mesh - 40-commit real-time clock-sync and Web Audio buffering implementation deployed live on Vercel. |
| **#31** | `78` | [**festos**](https://github.com/AmSach/festos) ([Live](https://festos-wheat.vercel.app)) | Full-Stack Products, Agents & Infra | `Python` | 17 Commits | Live at festos-wheat.vercel.app | 2,800-Person Logistics OS - Real constraint-driven operations engine with SQLite persistence, audit exports, and live Vercel deployment. |
| **#32** | `78` | [**crayondrift**](https://github.com/AmSach/crayondrift) | Distributed Systems & Protocols | `HTML` | Single HTML File | Yjs CRDT + WebRTC Mesh | Zero Build Step - Zero-infrastructure CRDT synchronization and P2P mesh signaling verified with test suite. |
| **#33** | `78` | [**FlashGrid**](https://github.com/AmSach/FlashGrid) | Security, Sandboxing & OSINT | `Python` | Serverless LAN Mesh | UDP Discovery + ECDH + AES-256-GCM - Implements full cryptographic handshake and chunked authenticated LAN transport without central servers or cloud relays. |
| **#34** | `78` | [**nexus-intel**](https://github.com/AmSach/nexus-intel) | Security, Sandboxing & OSINT | `JavaScript` | 2.15MB JS + FastAPI + ACPL/VOX Forecasting + SQLite - Multi-engine geopolitical telemetry and quantitative probability forecasting backed by persistent SQLite/WAL storage. |
| **#35** | `78` | [**pybox**](https://github.com/AmSach/pybox) | Security, Sandboxing & OSINT | `Python` | 200 Lines | Linux rlimits + seccomp Syscall Sandbox | Zero Docker - Direct kernel-level isolation primitives in ~200 lines of Python backed by unit tests and strict boundary validation. |
| **#36** | `78` | [**whispervault**](https://github.com/AmSach/whispervault) | AI & Model Compression | `TypeScript` | TypeScript + WebGPU LLM + Local RAG + Vitest | Zero Servers - Combines client-side WebGPU inference, local RAG indexing, Tailwind UI, and Vitest verification. |
| **#37** | `77` | [**chronoseries**](https://github.com/AmSach/chronoseries) | Distributed Systems & Protocols | `Python` | Pure Stdlib Python | Custom Columnar .cs Format | Delta + RLE Codecs - Custom binary columnar format and adaptive compression codecs implemented in pure standard-library Python with full test suite. |
| **#38** | `77` | [**echoprint**](https://github.com/AmSach/echoprint) | Security, Sandboxing & OSINT | `Python` | Zero-Dep Python | 500-Line TCP/IP OS Stack Fingerprinter | No nmap - Raw packet header analysis and deterministic OS signature matching without external scanning binaries. |
| **#39** | `77` | [**meshfwd**](https://github.com/AmSach/meshfwd) | Distributed Systems & Protocols | `Python` | Zero-Dep Python | PRoPHET DTN Routing | 30 Unit Tests - Mathematically grounded epidemic/probabilistic routing validated across 30 deterministic unit tests. |
| **#40** | `76` | [**causal-clock**](https://github.com/AmSach/causal-clock) | Distributed Systems & Protocols | `Python` | 1 star | Zero-Dep Python | Producer-Local Sequence Causal Ordering - Clean total-order causal invariance under arbitrary batch reordering and clock skew, backed by pyproject + tests. |
| **#41** | `76` | [**blinkspan**](https://github.com/AmSach/blinkspan) | Distributed Systems & Protocols | `Python` | Zero-Dep Single-File Python | Deterministic Packet Link Simulator - Seeded deterministic queue/jitter model eliminating flaky timing in protocol test suites. |
| **#42** | `76` | [**loramesh**](https://github.com/AmSach/loramesh) | Autonomous Robotics, Embedded & DSP | `Python` | Zero-Dep Python | Link Budget + Chirp Airtime + Duty-Cycle + Flood Routing - Accurate Semtech airtime equations and MAC-layer duty-cycle enforcement verified via unit tests. |
| **#43** | `75` | [**llm-foundry**](https://github.com/AmSach/llm-foundry) | AI & Model Compression | `Python` | 1 star | 19 Commits | Modular Memory, Tokenizer, Compression & Eval Workshop - 19-commit systems scaffold integrating multi-provider orchestration with structured benchmark JSON/Markdown reports. |
| **#44** | `75` | [**entropic-pegasus**](https://github.com/AmSach/entropic-pegasus) | AI & Model Compression | `Python` | 1 star | 13 Commits | Model-Agnostic Lossless Tensor Archive + LaTeX Paper - Early architectural foundation for Middleout-Lattice with LaTeX paper artifacts and byte-exact round-trip tests. |
| **#45** | `75` | [**mosaic-compress**](https://github.com/AmSach/mosaic-compress) | Low-Level C++, Graphics & Engines | `Python` | 1 star | Byte-Plane Entropy Transform + Zstd/LZMA | Beats bz2 Speed & Ratio - Simple, high-leverage domain transform validated with reproducible comparative benchmark harnesses. |
| **#46** | `75` | [**unlimited-ocr**](https://github.com/AmSach/unlimited-ocr) | Full-Stack Products, Agents & Infra | `Python` | Electron Desktop GUI + Python OCR IPC Pipeline | 100% Air-Gapped - Clean IPC bridge between Electron UI and offline Python document extraction with zero cloud uploads. |
| **#47** | `75` | [**MicroPyFW**](https://github.com/AmSach/MicroPyFW) | Autonomous Robotics, Embedded & DSP | `Python` | Asyncio-First MicroPython Firmware | ESP32/STM32 Drivers + OTA + State - Brings structured cooperative multitasking and modular driver/OTA lifecycle to bare-metal microcontrollers. |
| **#48** | `75` | [**swarmdraft**](https://github.com/AmSach/swarmdraft) | Autonomous Robotics, Embedded & DSP | `Python` | Zero-Dep Python | Deterministic Battery-Aware Sealed-Bid Swarm Auctions - Game-theoretic decentralized dispatch preventing single-robot depletion under intermittent connectivity. |
| **#49** | `75` | [**capseal**](https://github.com/AmSach/capseal) | Security, Sandboxing & OSINT | `Python` | Zero-Dep Python | Offline HMAC-SHA256 Capability Tokens - Self-contained cryptographic delegation primitives with unit-tested attenuation, expiry, and tamper verification. |
| **#50** | `75` | [**shardcast**](https://github.com/AmSach/shardcast) | Distributed Systems & Protocols | `Python` | Zero-Dep ~370-Line Python | UDP Multicast Discovery + 6-Char Code TCP - Complete peer discovery and streamed framing protocol in ~370 lines of pure stdlib Python with automated tests. |

---

## Complete Ranked Archive (`#51 - #123`: Tiers B, C & D)

<details>
<summary><strong>Tier B: Focused Utilities, Simulators & Domain Tools (#51 - #100, 50 Repositories, Score 60-74)</strong></summary>

| Rank | Score | Repository | Domain | Stack | Architectural Summary |
|:---:|:---:|:---|:---|:---:|:---|
| **#51** | `74` | [**Eoove**](https://github.com/AmSach/Eoove) | Full-Stack Products, Agents & Infra | `Python` | 211 Commits | Python + Vue 3 | Marr Computational-Level PersonVec Modeling - Highest commit count among web/AI prototypes with explicit architectural boundaries and QA verification suites. |
| **#52** | `74` | [**sarva**](https://github.com/AmSach/sarva) | Distributed Systems & Protocols | `HTML` | FastAPI + PostgreSQL + Next.js + Docker Worker Agent + LaTeX Docs - End-to-end distributed compute marketplace integrating node heartbeats, scheduling APIs, and cross-platform packaging. |
| **#53** | `73` | [**tailweave**](https://github.com/AmSach/tailweave) | Distributed Systems & Protocols | `Python` | Zero-Dep Python | Fan-Out Retry Tail-Latency & Metastable Collapse Simulator - Reproduces subtle metastable retry amplification cleanly in zero-dep Python with automated tests. |
| **#54** | `73` | [**beaconweave**](https://github.com/AmSach/beaconweave) | Distributed Systems & Protocols | `Python` | Zero-Dep Python | HMAC-SHA256 Replay-Safe Device Beacons - Strict replay-window state invariants and HMAC verification backed by deterministic unit tests. |
| **#55** | `73` | [**BinScope**](https://github.com/AmSach/BinScope) | Security, Sandboxing & OSINT | `Python` | Cryptographic Binary Provenance + Entropy Profiling for LLM Code - Addresses supply-chain verification of AI-authored binaries through reproducible entropy and structural signatures. |
| **#56** | `73` | [**edgeweave**](https://github.com/AmSach/edgeweave) | Distributed Systems & Protocols | `Python` | Zero-Dep Python | Time-Expanded Earliest-Arrival Contact Graph Routing - Time-dependent Dijkstra contact-graph routing in pure Python stdlib with unit-tested schedule edge cases. |
| **#57** | `73` | [**ghostmeet**](https://github.com/AmSach/ghostmeet) | Security, Sandboxing & OSINT | `TypeScript` | TypeScript + Cloudflare Durable Objects | Ephemeral Self-Destructing Chat - Edge-stateful serverless concurrency on Durable Objects with Wrangler deployment config and tests. |
| **#58** | `73` | [**quorumlight**](https://github.com/AmSach/quorumlight) | Distributed Systems & Protocols | `Python` | Zero-Dep Python | Battery-Weighted Median Consensus & Outlier Rejection - Fault-tolerant bounded aggregation tailored for power-constrained field networks. |
| **#59** | `73` | [**relayproof**](https://github.com/AmSach/relayproof) | Distributed Systems & Protocols | `Python` | Zero-Dep Python | Replay-Aware Cryptographic Delivery Receipts - Minimalist zero-dependency verification semantics with complete unit test suite. |
| **#60** | `72` | [**faultloom**](https://github.com/AmSach/faultloom) | Distributed Systems & Protocols | `Python` | Zero-Dep Python | Deterministic NDJSON Stream Fault Injector - Seed-reproducible stream corruption primitive validating idempotency and consumer ordering logic. |
| **#61** | `72` | [**SurfaceLedger**](https://github.com/AmSach/SurfaceLedger) | Full-Stack Products, Agents & Infra | `Python` | Zero-Dep Python AST | Public API Snapshotter & Breaking-Change Diff - Zero-execution AST surface extraction avoiding side effects during CI semver/API compatibility checks. |
| **#62** | `72` | [**tracelet**](https://github.com/AmSach/tracelet) | Distributed Systems & Protocols | `Python` | Zero-Dep Python | NDJSON Span Critical-Path Summarizer - Exact DAG critical-path computation over span trees in pure stdlib Python. |
| **#63** | `72` | [**driftlock**](https://github.com/AmSach/driftlock) | Distributed Systems & Protocols | `Python` | Zero-Dep Python | Authenticated Framing + Persistent Replay Guard - Persists nonce/sequence high-water marks across restarts to prevent replay attacks on intermittent links. |
| **#64** | `72` | [**ember-sense**](https://github.com/AmSach/ember-sense) | Autonomous Robotics, Embedded & DSP | `Python` | Bounded UDP Embedded Telemetry + Online Statistical Anomaly Collector - Self-contained edge telemetry loop running without cloud brokers or external ML runtimes. |
| **#65** | `72` | [**packetloom**](https://github.com/AmSach/packetloom) | Distributed Systems & Protocols | `Python` | Zero-Dep Python | Contact-Window Bundle Forwarding Planner - Clean deterministic contact scheduling algorithm verified by test suite. |
| **#66** | `71` | [**Omega-System**](https://github.com/AmSach/Omega-System) | Full-Stack Products, Agents & Infra | `Python` | 51 Commits | Python + TypeScript | Vectorized Memory Mesh + Swarm Scheduler - Full swarm orchestration scaffold with multi-session devlogs and Python/TypeScript runtime separation. |
| **#67** | `71` | [**DefSpace**](https://github.com/AmSach/DefSpace) ([Live](https://def-space.vercel.app)) | Autonomous Robotics, Embedded & DSP | `HTML` | Live at def-space.vercel.app | Defence Space Agency iDEX PRIME X #9 Build - Domain-specific defence simulation deployed cleanly as an interactive web application with Vercel CI. |
| **#68** | `71` | [**tomcat**](https://github.com/AmSach/tomcat) ([Live](https://tomcat-plum.vercel.app)) | Low-Level C++, Graphics & Engines | `JavaScript` | Live at tomcat-plum.vercel.app | 2.6MB JS | F-14A/B Digital Twin - Substantial 2.6MB JavaScript aerospace simulation and avionics visualization built from formal `SPEC.md`. |
| **#69** | `71` | [**netpulse**](https://github.com/AmSach/netpulse) | Distributed Systems & Protocols | `Python` | Zero-Dep Python | Explainable Passive Packet Health Diagnostics - Zero-dependency passive network telemetry aggregator backed by unit tests and examples. |
| **#70** | `71` | [**parrotnet**](https://github.com/AmSach/parrotnet) | Full-Stack Products, Agents & Infra | `Python` | Zero-Dep Stdio NDJSON Protocol | Agent Bus, Pipe & Proxy - Clean IPC framing spec (`PROTOCOL.md`) with composable bus/pipe/proxy primitives and unit tests. |
| **#71** | `70` | [**sentience**](https://github.com/AmSach/sentience) | Full-Stack Products, Agents & Infra | `Python` | 1 star | Local AI Computer Desktop Suite (Multi-LLM BYOK + Tool Execution) - Full desktop execution environment packaged with native Windows install/launch scripts. |
| **#72** | `70` | [**cosmicpulse**](https://github.com/AmSach/cosmicpulse) ([Live](https://cosmicpulse-five.vercel.app)) | Low-Level C++, Graphics & Engines | `JavaScript` | Live at cosmicpulse-five.vercel.app | Three.js + Hohmann Transfer Planner - Accurate orbital transfer math embedded in an interactive 3D WebGL mission planner. |
| **#73** | `70` | [**btc-research**](https://github.com/AmSach/btc-research) | Quantitative Finance & Causal ML | `Python` | 3-Agent (Technical / On-Chain / Macro) Weighted Signal Consensus - Structured multi-agent signal schema with automated scheduling docs and deterministic weighted aggregation. |
| **#74** | `70` | [**sift-sim**](https://github.com/AmSach/sift-sim) | Security, Sandboxing & OSINT | `Python` | Zero-Dep Python | 5 Payload/Stego/Smuggling Detectors for LLM Output - Fast zero-dependency defense layer for downstream agent pipelines with full test suite and CLI. |
| **#75** | `70` | [**btc-router**](https://github.com/AmSach/btc-router) | Quantitative Finance & Causal ML | `Python` | Mempool Analysis + Dynamic Fee Estimation + UTXO Branch-and-Bound Selection - Solves knapsack/UTXO coin selection and fee modeling directly from mempool snapshots. |
| **#76** | `70` | [**cowrie**](https://github.com/AmSach/cowrie) | Distributed Systems & Protocols | `Python` | Zero-Dep Process Crash Watcher | Signal + Exit Code + Peak RSS JSON - Clean systems telemetry wrapper eliminating silent CI/worker crash debugging blind spots. |
| **#77** | `70` | [**prompt-shield**](https://github.com/AmSach/prompt-shield) | Security, Sandboxing & OSINT | `Python` | Zero-Dep 200-Line Python | 18+ Injection Signatures | <1ms Risk Score - Deterministic sub-millisecond guardrail primitive validated against adversarial prompt fixtures. |
| **#78** | `69` | [**WhisperBridge**](https://github.com/AmSach/WhisperBridge) | AI & Model Compression | `Python` | 1 star | Offline Voice Transcription + Speaker Diarization CLI - Clean packaged Python CLI with automated tests and local diarization pipeline. |
| **#79** | `69` | [**ComputePool-Grid**](https://github.com/AmSach/ComputePool-Grid) | Distributed Systems & Protocols | `Python` | Next.js + FastAPI + PostgreSQL + Docker Node Agent Grid - Early unified precursor to the Sarva compute grid spanning backend API, frontend dashboard, and node daemon. |
| **#80** | `69` | [**claw**](https://github.com/AmSach/claw) | Full-Stack Products, Agents & Infra | `Python` | Python + TypeScript + Browser Automation | Local Agent Stack - Multi-runtime local agent orchestration pairing Python control server with TS/HTML browser control. |
| **#81** | `69` | [**lora-lamp**](https://github.com/AmSach/lora-lamp) | AI & Model Compression | `Python` | Local Chat-History -> Consumer Laptop LoRA Fine-Tuning Pipeline - Automates dataset curation, adapter training, and evaluation locally with test coverage. |
| **#82** | `68` | [**ai-finder**](https://github.com/AmSach/ai-finder) | Full-Stack Products, Agents & Infra | `Python` | 69 Commits | CI Tested | 13 Global/Asian/FOSS Directory Crawlers + K8s - 69 commits with automated pytest CI, structured deduplication, and deployment tooling. |
| **#83** | `68` | [**nfs-web-racer**](https://github.com/AmSach/nfs-web-racer) | Low-Level C++, Graphics & Engines | `TypeScript` | TypeScript + Vite + Three.js | 3D Urban Free-Roam Arcade Physics - Real-time 3D WebGL vehicle dynamics and game loop documented in `GAME_DESIGN_DOCUMENT.md`. |
| **#84** | `67` | [**babelbeacon**](https://github.com/AmSach/babelbeacon) | Distributed Systems & Protocols | `Python` | Pure Stdlib Python | Offline MaxMind MMDB Reader + Haversine + TZ - Clean zero-dependency binary MMDB parser and immutable result dataclass with unit tests. |
| **#85** | `67` | [**mcp-inspector**](https://github.com/AmSach/mcp-inspector) | Full-Stack Products, Agents & Infra | `TypeScript` | TypeScript + Bun + Vite + Vitest | MCP Protocol Debugger - Typed TypeScript tooling with automated unit tests and fast Bun/Vite developer ergonomics. |
| **#86** | `66` | [**ProbeSentinel**](https://github.com/AmSach/ProbeSentinel) | Security, Sandboxing & OSINT | `Python` | Passive 802.11 WiFi Probe-Request Tracker Detector + OUI MAC DB - Addresses physical wireless tracking via passive frame analysis and local MAC OUI database matching. |
| **#87** | `66` | [**WhisperProbe**](https://github.com/AmSach/WhisperProbe) | Distributed Systems & Protocols | `Python` | Self-Hosted Network Probe | REST API + WebSocket Stream + Dashboard - Unifies OS network diagnostics into a reactive WebSocket dashboard with test suite. |
| **#88** | `65` | [**datapop**](https://github.com/AmSach/datapop) | Quantitative Finance & Causal ML | `Python` | 1 star | Single-Line Relational Synthetic Tabular Dataset Generator - Solves relational foreign-key consistency in lightweight synthetic tabular data generation. |
| **#89** | `65` | [**NeuroShell**](https://github.com/AmSach/NeuroShell) | Security, Sandboxing & OSINT | `Python` | 1 star | Dry-Run Guarded Natural-Language-to-Shell Execution - Prioritizes explicit execution sandboxing and user confirmation ahead of shell invocation. |
| **#90** | `65` | [**PyVesc**](https://github.com/AmSach/PyVesc) | Autonomous Robotics, Embedded & DSP | `Python` | 114 Commits | Hardened VESC Motor Controller Serial Packet Protocol - Fixes real-world packet framing and serial edge cases for hardware dynamometer control. |
| **#91** | `65` | [**PromptForge**](https://github.com/AmSach/PromptForge) | Full-Stack Products, Agents & Infra | `Python` | Git-Like Prompt Version Control, Diffing, Cherry-Pick & Regression CLI - Introduces deterministic regression testing and content-addressed history to prompt iteration. |
| **#92** | `64` | [**NeuroCLI**](https://github.com/AmSach/NeuroCLI) | Full-Stack Products, Agents & Infra | `Python` | Local LLM Shell Copilot + History-Adaptive Suggestions - Clean packaged Python CLI with unit test verification and zero cloud dependency. |
| **#93** | `62` | [**Sentinel**](https://github.com/AmSach/Sentinel) ([Live](https://sentinel-three-peach.vercel.app)) | Quantitative Finance & Causal ML | `JavaScript` | Live at sentinel-three-peach.vercel.app | AML & ACPL Analytics - Delivers domain-focused AML anomaly inspection and interactive analytics views. |
| **#94** | `62` | [**gitcognitive**](https://github.com/AmSach/gitcognitive) | Full-Stack Products, Agents & Infra | `Python` | Diff-Trained Semantic Commit Message Synthesizer - Grounds commit synthesis in historical repo style rather than generic diff summaries. |
| **#95** | `62` | [**subtracker**](https://github.com/AmSach/subtracker) | Full-Stack Products, Agents & Infra | `Python` | Zero-Dep Pure Stdlib YAML AI/SaaS Subscription ROI Tracker - Demonstrates strict zero-dependency discipline including hand-rolled YAML parsing and unit tests. |
| **#96** | `61` | [**Agada**](https://github.com/AmSach/Agada) | Full-Stack Products, Agents & Infra | `JavaScript` | 1 star | Early Medicine Strip Assistant (Precursor to AgadaHealth) - Validated the core medicine verification loop later scaled in the 113-commit `agadahealth` platform. |
| **#97** | `61` | [**india-daily**](https://github.com/AmSach/india-daily) | Full-Stack Products, Agents & Infra | `Python` | 600+ RSS Feeds -> Semantic Deduplication -> Automated 8 AM IST Brief - High-volume feed ingestion and story-clustering automation with skill-documented execution. |
| **#98** | `61` | [**ZoClone**](https://github.com/AmSach/ZoClone) | Full-Stack Products, Agents & Infra | `Python` | Open-Source Python Reimplementation of Agent + Skills + Compute Stack - Modular clean-room architecture decomposing proprietary agent computer abstractions. |
| **#99** | `60` | [**embeddings-project**](https://github.com/AmSach/embeddings-project) | Full-Stack Products, Agents & Infra | `Python` | MUN Geopolitical SQLite Vector DB + Electron UI (Predecessor) - Implements working ingestion, SQLite `mun_research.db` persistence, and Electron desktop integration. |
| **#100** | `60` | **sentience-final** *(Private)* | Full-Stack Products, Agents & Infra | `Python` | Private Build | 5.09 MB Local AI Computer Distribution - Self-contained offline workstation packaging combining Python execution backend with HTML/JS interface. |

</details>

<details>
<summary><strong>Tier C: Split Microservices, Archived Milestones & Staging Branches (#101 - #118, 18 Repositories, Score 35-59)</strong></summary>

| Rank | Score | Repository | Domain | Stack | Architectural Summary |
|:---:|:---:|:---|:---|:---:|:---|
| **#101** | `59` | [**sentience-v2**](https://github.com/AmSach/sentience-v2) | Full-Stack Products, Agents & Infra | `Python` | Desktop Local AI Computer App Build - Modular local assistant runner bridging CLI/desktop ergonomics. |
| **#102** | `58` | [**munchkin**](https://github.com/AmSach/munchkin) | Full-Stack Products, Agents & Infra | `HTML` | Windows Installer & Daemon Packaging for Munchkin AI - Turnkey Windows service installation and daemon scripts complementing `munchkin-ai`. |
| **#103** | `56` | [**sarva-backend**](https://github.com/AmSach/sarva-backend) | Distributed Systems & Protocols | `Python` | 15 Commits | FastAPI + Docker + Railway Compute Pool Backend - Production-ready FastAPI + Docker service split out from the Sarva grid monorepo. |
| **#104** | `56` | [**compute-pool-backend**](https://github.com/AmSach/compute-pool-backend) | Distributed Systems & Protocols | `Python` | 14 Commits | FastAPI + Docker ComputePool API Service - Containerized API service cleanly decoupled via Docker Compose and Railway deployment specs. |
| **#105** | `52` | [**sarva-frontend**](https://github.com/AmSach/sarva-frontend) | Distributed Systems & Protocols | `TypeScript` | 7 Commits | Next.js + TypeScript Compute Pool Control Plane - Typed Next.js operator dashboard decoupled for independent Vercel deployment. |
| **#106** | `52` | [**compute-pool**](https://github.com/AmSach/compute-pool) | Distributed Systems & Protocols | `TypeScript` | 6 Commits | TypeScript + Next.js Compute Grid UI - Typed dashboard layer accompanying `compute-pool-backend`. |
| **#107** | `52` | [**nexus-server**](https://github.com/AmSach/nexus-server) | Security, Sandboxing & OSINT | `Python` | Python + Bun SQLite ACPL Engine & Cron OSINT Scrapers - Combines direct `bun:sqlite` read paths with scheduled OSINT scrapers. |
| **#108** | `49` | [**amsach-portfolio**](https://github.com/AmSach/amsach-portfolio) ([Live](https://amsach.github.io/amsach-portfolio/)) | Repositories, Mirrors & Placeholders | `JavaScript` | Live at amsach.github.io/amsach-portfolio/ | Neovim Canvas2D UI - Zero-build ES-module interactive UI demonstrating Canvas 2D rendering and keyboard-first UX. |
| **#109** | `48` | [**amsach.github.io**](https://github.com/AmSach/amsach.github.io) ([Live](https://amansachan.com)) | Repositories, Mirrors & Placeholders | `HTML` | Live Root GitHub Pages Site (amsach.github.io) - Static generator and zero-build web showcase uniting all engineering systems in one domain. |
| **#110** | `48` | [**sarva-node**](https://github.com/AmSach/sarva-node) | Distributed Systems & Protocols | `Python` | Dockerized Python Compute Worker Agent for Sarva - Minimal Docker worker image engineered for low-friction node onboarding. |
| **#111** | `48` | [**compute-pool-frontend**](https://github.com/AmSach/compute-pool-frontend) | Distributed Systems & Protocols | `TypeScript` | Next.js Standalone Build Frontend for ComputePool - Container-friendly standalone Next.js build deployment target. |
| **#112** | `48` | [**compute-pool-node**](https://github.com/AmSach/compute-pool-node) | Distributed Systems & Protocols | `Python` | Dockerized Worker Agent Image for ComputePool - Lightweight containerized worker daemon for decentralized grid testing. |
| **#113** | `42` | [**Lingua-PDF**](https://github.com/AmSach/Lingua-PDF) | Repositories, Mirrors & Placeholders | `HTML` | 10 Commits | Archived v23 Predecessor -> Superseded by AmSach/Lingua - Preserved architectural milestone cleanly superseded by `Lingua`. |
| **#114** | `41` | [**AmSach**](https://github.com/AmSach/AmSach) | Repositories, Mirrors & Placeholders | `None` | GitHub Profile Landing Page (github.com/AmSach) - Public front door for GitHub visitors linking projects, benchmarks, and external research profiles. |
| **#115** | `40` | [**essay-vault**](https://github.com/AmSach/essay-vault) | Repositories, Mirrors & Placeholders | `TypeScript` | Archived Next.js + Drizzle + Clerk Essay Publishing Platform - Complete typed web app archived after scope pivot. |
| **#116** | `39` | [**sentience-v3**](https://github.com/AmSach/sentience-v3) | Repositories, Mirrors & Placeholders | `Python` | Stale PySide6 Desktop Branch -> Merged into AmSach/sentience - Historical branch preserved for traceability. |
| **#117** | `37` | **hive-fixes** *(Private)* | Repositories, Mirrors & Placeholders | `Python` | Private Staging Repo | Upstream Hive Bugfix Workspace - Staging/patch workspace rather than an original standalone project. |
| **#118** | `36` | [**litellm-pr-28738**](https://github.com/AmSach/litellm-pr-28738) | Repositories, Mirrors & Placeholders | `Python` | Isolated Staging Copy for BerriAI/litellm OpenAI Streaming PR #28738 - Upstream PR isolation branch, not an original authored codebase. |

</details>

<details>
<summary><strong>Tier D: Test Fixtures & Empty Repository Stubs (#119 - #123, 5 Repositories, Score 0-34)</strong></summary>

| Rank | Score | Repository | Domain | Stack | Architectural Summary |
|:---:|:---:|:---|:---|:---:|:---|
| **#119** | `16` | [**buggy-calculator**](https://github.com/AmSach/buggy-calculator) | Repositories, Mirrors & Placeholders | `Python` | 2 Commits | 102B Python Sandbox Fixture - Tiny deterministic test fixture, ranked honestly near the bottom. |
| **#120** | `5` | [**AmanSachanResearch**](https://github.com/AmSach/AmanSachanResearch) | Repositories, Mirrors & Placeholders | `None` | 0 Commits / 0 KB Placeholder (Consolidated into amsach.github.io) - 0-byte empty repository stub. |
| **#121** | `5` | [**claw-local**](https://github.com/AmSach/claw-local) | Repositories, Mirrors & Placeholders | `None` | 0 Commits / 0 KB Placeholder (Consolidated into AmSach/claw) - 0-byte empty repository stub. |
| **#122** | `5` | [**MeshMind**](https://github.com/AmSach/MeshMind) | Repositories, Mirrors & Placeholders | `None` | 0 Commits / 0 KB Placeholder - 0-byte empty repository stub. |
| **#123** | `5` | [**tv-calibration**](https://github.com/AmSach/tv-calibration) | Repositories, Mirrors & Placeholders | `None` | 0 Commits / 0 KB Placeholder (Work Live in Fork tv-calibration-1 / PR #356) - 0-byte empty repository stub. |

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
