<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/dossier-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/dossier-light.svg" />
  <img alt="Aman Sachan Engineering Receipts" src="./assets/dossier-dark.svg" width="100%" />
</picture>

<p align="center">
  <a href="https://amsach.github.io/"><img src="https://img.shields.io/badge/Neovim%20Portfolio-amsach.github.io-10B981?style=for-the-badge" alt="Neovim Portfolio" /></a>
  <a href="https://amsach.github.io/maple/"><img src="https://img.shields.io/badge/MAPLE%20Research-amsach.github.io%2Fmaple-F59E0B?style=for-the-badge" alt="MAPLE Research" /></a>
  <a href="https://huggingface.co/AmSach"><img src="https://img.shields.io/badge/HuggingFace-AmSach-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="HuggingFace" /></a>
  <a href="https://scholar.google.com/citations?user=dfgiWLYAAAAJ&hl=en"><img src="https://img.shields.io/badge/Google%20Scholar-Aman%20Sachan-4285F4?style=for-the-badge&logo=googlescholar&logoColor=white" alt="Google Scholar" /></a>
  <a href="https://doi.org/10.5281/zenodo.24344372"><img src="https://img.shields.io/badge/Zenodo%20DOI-10.5281%2Fzenodo.24344372-0284C7?style=for-the-badge" alt="Zenodo DOI" /></a>
  <a href="https://doi.org/10.34740/KAGGLE/M/786779"><img src="https://img.shields.io/badge/Kaggle%20DOI-10.34740%2FKAGGLE%2FM%2F786779-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" alt="Kaggle DOI" /></a>
</p>

If a 35B MoE model refuses to fit in a 6 GB laptop GPU, I surgically excise cold GGUF expert tensors until it runs at **41-101 tok/s in VRAM**. If Zstd, Brotli, and LZMA leave entropy on the table, I write a division-free SIMD range coder in C++. If a 3D survival shooter expects Unreal or Unity, I build the 3D rasterizer, physics, zombie AI, and positional WAV mixer in **400 KB of pure C++**.

- **117 public repositories** ranked hardest-first in my interactive Neovim showcase -> **[amsach.github.io](https://amsach.github.io/)**
- **182 upstream PRs** across 159 open-source projects (**59 merged**, **65 open**, **58 submitted**) spanning `tensorflow/tensorflow`, `microsoft/vscode`, `redis/redis`, `kubernetes/kubernetes`, `golang/go`, `rust-lang/rust`, `python/cpython`, `openssl/openssl`, `nodejs/node`, `rmartin16/qbittorrent-api`, `thepowersgang/mrustc`, `BerriAI/litellm`, and `semgrep`
- **Published DOIs & Podiums:** Zenodo (`10.5281/zenodo.24344372`), Kaggle (`10.34740/KAGGLE/M/786779`), Show HN `#50463281`, `llama.cpp` `#31894`, IIT Bombay Techfest Runner-Up, IIT Kanpur Techkriti 2nd Runner-Up, ISRO Antariksh Top-50, IIM Bangalore & IIM Indore National Finalist

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/builds-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/builds-light.svg" />
  <img alt="Flagship Systems Matrix" src="./assets/builds-dark.svg" width="100%" />
</picture>

---

## Proof of Engineering (Selected Deep Builds)

### 1. [MAPLE](https://github.com/AmSach/maple) (`65★`) - Structural MoE Binary Surgery for 6 GB Consumer GPUs
*Integrated [`qwen4/`](https://github.com/AmSach/maple/tree/master/qwen4) | [Research Site](https://amsach.github.io/maple/) | [HuggingFace Weights](https://huggingface.co/collections/AmSach/maple-sub-5gb-mixture-of-experts-models-6af8467951c779a9e35a327e) | [Show HN #50463281](https://news.ycombinator.com/item?id=50463281)*
- **DeepSeek-Coder-V2-Lite (16B MoE):** Pruned `8.57 GB -> 4.50 GiB` (`4.83 GB` GGUF, `54/64` routed + 2 shared experts), hitting **`101.08 tok/s`** in VRAM (`3.08x` faster than dense 8B on the same RTX 4050 Laptop 6 GB GPU).
- **Gemma 4 26B-A4B (25.23B MoE):** Shrunk `9.92 GB -> 4.75 GB` (`48/128` experts retained), hitting **`52.13 tok/s`** in-VRAM while holding **`71.95%` HumanEval** and **`65.37%` MBPP**.
- **Qwen4-35B-A3B (`256` experts + Engram PLE):** Consolidated under `qwen4/` with zero-contamination calibration guards (`128exp` `7.76 GB` + `11.52 GB` SSD-streamed Engram PLE -> **`94.00%` ARC-C, `75.00%` MMLU, `73.00%` GSM8K, `100%` Tool/JSON, `409.30` pp512 / `21.81` tg128 TPS**; `88exp-EN` fits under **`5.96 GB`** at **`816.85` pp512 / `29.26` tg128 TPS**).

### 2. [middleout-lattice](https://github.com/AmSach/middleout-lattice) - Division-Free `WaveRC-2` SIMD Lossless Range Coder
- Engineered a dual-lane division-free range coder + Linear SA-IS suffix sort in C++ that compresses the `2.81 MB` Canterbury Corpus in **`19.68 ms` (`5.03x` ratio)** at **`142.8 MB/s` encode / `378.7 MB/s` decode**.
- Hits a **`7.180` Weissman score** on 3D geometric meshes and beats **Zstd-3, Bzip2-9, Brotli-11, and LZMA-9** across prose, executables, source headers, and float meshes (also used to self-compress its own native Windows installer from `16.1 MB -> 8.16 MB`).

### 3. [voxelnav](https://github.com/AmSach/voxelnav) (`26★`) & [GhostPilot](https://github.com/AmSach/GhostPilot) (`6★`) - Real-Time Robotics & Drone Autonomy
- **VoxelNav (`C++` / ROS2 / Nav2):** Real-time 3D semantic voxel occupancy mapper and Nav2 costmap plugin running at **`<100ms` latency on Jetson Nano** hardware.
- **GhostPilot (`Python` / VINS-Mono / Nav2):** GPS-denied autonomous UAV navigation stack pairing VINS-Mono visual-inertial SLAM, Nav2 planners, and natural-language LLM mission parsing (`technical-paper.md` + simulation test harness).

### 4. [CMF-Infinity](https://github.com/AmSach/CMF-Infinity) & [kvquant](https://github.com/AmSach/kvquant) (`7★`) - Non-Token Field Models & INT2/INT4 KV Compression
- **CMF-Infinity (`149` files, Python + C++/CUDA scaffold):** Prototypes Continuous Meaning Field language modeling (`dz/dt = F_theta(z, c, t)`) replacing discrete softmax token bottlenecks with dilated CNN context encoders and Neural ODE integration trajectories.
- **KVQuant (`7★`):** Drop-in asymmetric INT2/INT4 Key-Value cache compressor shrinking Transformer context memory to fit long-context `70B`-class footprints inside `8 GB` RAM budgets.

### 5. [DefSpace](https://github.com/AmSach/DefSpace) (iDEX PRIME X #9) · [attempt-3d-engine](https://github.com/AmSach/attempt-3d-engine) · [latency-engine](https://github.com/AmSach/latency-engine)
- **DefSpace:** Defence Space Agency (DSA) Space Contingency Training Simulator built for the **iDEX PRIME X #9 initiative (`Rs 10 Crore` grant build)** with live TLE orbital propagation.
- **Attempt 3D Engine:** Complete from-scratch 3D game engine and Zombie Survival FPS in **100% pure C++** (custom rasterizer, procedural meshes, 6-DOF camera, spatial stereo audio, vehicle suspension) compiled to **`400 KB`** with zero external frameworks.
- **LatencyEngine:** Sub-millisecond **C++20 lock-free ring buffer** & AsyncIO statistical arbitrage and delta-neutral perp funding engine (`Binance / Bybit / Alpaca`) with L2 orderbook slippage modeling.

### 6. [sos](https://github.com/AmSach/sos) (`863` source files) · [kernelweave](https://github.com/AmSach/kernelweave) · [alphadesk-quant](https://github.com/AmSach/alphadesk-quant) · [decision-analytics-engine](https://github.com/AmSach/decision-analytics-engine)
- **SOS (`6.7 MB` Python) + KernelWeave (`78` files) + Neumann (`64` files):** Distributed MCP-native agent OS over Redis pub/sub & SSE, self-compiling LLM skill kernels, and deterministic symbolic agent routing.
- **AlphaDesk Quant + Decision Analytics Engine + Nexus (`103` files) + AgadaHealth (`42` files):** Bull-vs-bear SEC filing debate workstation, DiD/2SLS/PSM causal econometrics & desktop node-spreadsheet engine, real-time GDELT/satellite OSINT, and medical OCR strip composition matcher.

---

## Upstream Open-Source Contributions (`182` PRs: `59` Merged · `65` Open · `58` Submitted)

Sorted strictly by upstream repository scale/adoption (`stars`) with exact PR states:

### Highlighted Flagship Systems, Runtimes, Tools & Infrastructure PRs

| Upstream Repo | Repo Scale | PR | State | Engineering Impact |
|:---|:---:|:---:|:---:|:---|
| [`tensorflow/tensorflow`](https://github.com/tensorflow/tensorflow) | **201.4k★** | [#117023](https://github.com/tensorflow/tensorflow/pull/117023) | `MERGED` | Prevented floating-point underflow in `sign()` by promoting `complex_abs` to `float64` inside `math_ops`. |
| [`microsoft/vscode`](https://github.com/microsoft/vscode) | **195.5k★** | [#313804](https://github.com/microsoft/vscode/pull/313804) | `OPEN` | Fixed chat markdown link resolver to skip `#fragment`-only anchors instead of raising false "File not found" warnings. |
| [`golang/go`](https://github.com/golang/go) | **139.6k★** | [#78988](https://github.com/golang/go/pull/78988), [#78970](https://github.com/golang/go/pull/78970) | `SUBMITTED` | Fixed O(n^2) quadratic string concatenation in `net/mail` `consumePhrase` and rejected non-IPv6 bracket hosts in `SplitHostPort`. |
| [`kubernetes/kubernetes`](https://github.com/kubernetes/kubernetes) | **129.0k★** | [#138609](https://github.com/kubernetes/kubernetes/pull/138609) | `SUBMITTED` | Extended Kubernetes UID/GID validation bounds cleanly up to full `uint32` max (`0xffffffff`). |
| [`nodejs/node`](https://github.com/nodejs/node) | **123.7k★** | [#63004](https://github.com/nodejs/node/pull/63004), [#62987](https://github.com/nodejs/node/pull/62987) | `SUBMITTED` | Added `writableObjectMode`/`writableNeedDrain` stream getters to `Http2ServerResponse` and fixed `util.inspect` numeric separators. |
| [`rust-lang/rust`](https://github.com/rust-lang/rust) | **122.5k★** | [#155862](https://github.com/rust-lang/rust/pull/155862) | `SUBMITTED` | Fixed rustc compiler ICE/panic in SSA range propagation when assert target is self-dominating. |
| [`python/cpython`](https://github.com/python/cpython) | **78.1k★** | [#149042](https://github.com/python/cpython/pull/149042), [#149039](https://github.com/python/cpython/pull/149039) | `SUBMITTED` | Replaced backtracking `http.cookies` regex with linear-time match and fixed `Bdb.clear_all_file_breaks` iterate-and-delete bug. |
| [`redis/redis`](https://github.com/redis/redis) | **78.0k★** | [#15117](https://github.com/redis/redis/pull/15117) | `SUBMITTED` | Guarded `streamFreeNACK` calls in `rdb.c` with explicit NULL pointer checks. |
| [`BerriAI/litellm`](https://github.com/BerriAI/litellm) | **64.6k★** | [#28738](https://github.com/BerriAI/litellm/pull/28738), [#28035](https://github.com/BerriAI/litellm/pull/28035) | `SUBMITTED` | Aligned synthetic streaming usage chunks (`choices:[]`) to OpenAI spec and guarded Langfuse callback params against `None`. |
| [`run-llama/llama_index`](https://github.com/run-llama/llama_index) | **53.2k★** | [#22067](https://github.com/run-llama/llama_index/pull/22067) | `SUBMITTED` | Recorded missing `ToolMessage` records for frontend `tool_call_ids` across ag-ui workflow suspend boundaries. |
| [`airbnb/lottie-web`](https://github.com/airbnb/lottie-web) | **32.8k★** | [#3203](https://github.com/airbnb/lottie-web/pull/3203) | `OPEN` | Added null-safety guard for `process` in `DataManager` web worker `onmessage` handler. |
| [`openssl/openssl`](https://github.com/openssl/openssl) | **31.7k★** | [#30992](https://github.com/openssl/openssl/pull/30992) | `SUBMITTED` | Fixed BIGNUM context teardown ordering (`BN_CTX_end` before `BN_CTX_free`) inside `ossl_sm2_encrypt`. |
| [`Chuyu-Team/Dism-Multi-language`](https://github.com/Chuyu-Team/Dism-Multi-language) | **20.9k★** | [#1185](https://github.com/Chuyu-Team/Dism-Multi-language/pull/1185) | `MERGED` | Fixed English localization strings inside core Windows DISM servicing toolkit (`issue #1184`). |
| [`semgrep/semgrep`](https://github.com/semgrep/semgrep) | **18.2k★** | [#11670](https://github.com/semgrep/semgrep/pull/11670) | `OPEN` | Authored Go SQL injection static-analysis taint rule covering `GORM Raw()` + `query.Get` + `fmt.Sprintf`. |
| [`golang/tools`](https://github.com/golang/tools) | **8.0k★** | [#645](https://github.com/golang/tools/pull/645) | `OPEN` | Guarded `gopls` `ExtractToNewFile` refactoring handler against panic/crash on invalid AST bounds. |
| [`nteract/papermill`](https://github.com/nteract/papermill) | **6.5k★** | [#879](https://github.com/nteract/papermill/pull/879) | `OPEN` | Fixed CLI parameter parsing when values contain `=` delimiters. |
| [`autokey/autokey`](https://github.com/autokey/autokey) | **3.9k★** | [#1168](https://github.com/autokey/autokey/pull/1168) | `MERGED` | Cleaned leftover debug `print()` calls in `UnityLauncher.rebuild_menu`. |
| [`openags/paper-search-mcp`](https://github.com/openags/paper-search-mcp) | **3.3k★** | [#72](https://github.com/openags/paper-search-mcp/pull/72), [#85](https://github.com/openags/paper-search-mcp/pull/85) | `MERGED` | Hardened Semantic Scholar `None` `fieldsOfStudy` handling and replaced bare `except:` catches in `iacr.py`. |
| [`thepowersgang/mrustc`](https://github.com/thepowersgang/mrustc) | **2.6k★** | [#413](https://github.com/thepowersgang/mrustc/pull/413) | `MERGED` | Replaced deprecated bare string exception raises in alternative Rust compiler `demangle.py`. |
| [`huggingface/lighteval`](https://github.com/huggingface/lighteval) | **2.6k★** | [#1236](https://github.com/huggingface/lighteval/pull/1236) | `OPEN` | Fixed out-of-bounds `IndexError` in `Doc.get_golds()` evaluation path. |
| [`bugsink/bugsink`](https://github.com/bugsink/bugsink) | **2.2k★** | [#382](https://github.com/bugsink/bugsink/pull/382) | `MERGED` | Fixed stacktrace module name/version collision layout via wrap guards. |
| [`HuangOwen/Awesome-LLM-Compression`](https://github.com/HuangOwen/Awesome-LLM-Compression) | **1.9k★** | [#196](https://github.com/HuangOwen/Awesome-LLM-Compression/pull/196) | `MERGED` | Indexed **MAPLE** into the canonical LLM compression literature repository. |
| [`rmartin16/qbittorrent-api`](https://github.com/rmartin16/qbittorrent-api) | **518★** | [#627](https://github.com/rmartin16/qbittorrent-api/pull/627), [#628](https://github.com/rmartin16/qbittorrent-api/pull/628) | `MERGED` | Fixed qBittorrent client API code syntax examples and `rss_move_item` docstring contracts. |
| [`kaanozhan/Frame`](https://github.com/kaanozhan/Frame) | **462★** | [#58](https://github.com/kaanozhan/Frame/pull/58) | `MERGED` | Patched Stored/DOM XSS in markdown preview and plugin install command execution. |
| [`ggml-org/llama.cpp`](https://github.com/ggml-org/llama.cpp) | **100k+★** | [#31894](https://github.com/ggml-org/llama.cpp/discussions/31894) | `SHOWCASE` | Community showcase running Sub-5GB Gemma 4 26B & DeepSeek-V2-Lite 100% in VRAM. |

<details>
<summary><strong>Full Ledger of All 59 Merged Upstream PRs (Sorted by Upstream Stars)</strong></summary>

| # | Stars | Upstream Repository | PR | Title |
|:---:|:---:|:---|:---:|:---|
| 1 | **201.4k*** | [`tensorflow/tensorflow`](https://github.com/tensorflow/tensorflow) | [#117023](https://github.com/tensorflow/tensorflow/pull/117023) | fix math_ops: use float64 for complex_abs in sign() to avoid underflow for small inputs |
| 2 | **20.9k*** | [`Chuyu-Team/Dism-Multi-language`](https://github.com/Chuyu-Team/Dism-Multi-language) | [#1185](https://github.com/Chuyu-Team/Dism-Multi-language/pull/1185) | fix: correct 4 English typos in en.xml (issue #1184) |
| 3 | **3.9k*** | [`autokey/autokey`](https://github.com/autokey/autokey) | [#1168](https://github.com/autokey/autokey/pull/1168) | fix: remove leftover debug print() calls in UnityLauncher.rebuild_menu |
| 4 | **3.3k*** | [`openags/paper-search-mcp`](https://github.com/openags/paper-search-mcp) | [#85](https://github.com/openags/paper-search-mcp/pull/85) | fix: replace bare except: with except Exception: in iacr.py |
| 5 | **3.3k*** | [`openags/paper-search-mcp`](https://github.com/openags/paper-search-mcp) | [#72](https://github.com/openags/paper-search-mcp/pull/72) | fix: handle None fieldsOfStudy in Semantic Scholar parser |
| 6 | **2.6k*** | [`thepowersgang/mrustc`](https://github.com/thepowersgang/mrustc) | [#413](https://github.com/thepowersgang/mrustc/pull/413) | fix(scripts): use RuntimeError instead of bare string in demangle.py |
| 7 | **2.2k*** | [`bugsink/bugsink`](https://github.com/bugsink/bugsink) | [#382](https://github.com/bugsink/bugsink/pull/382) | fix: prevent module name overlap with version using break-words and flex-wrap |
| 8 | **1.9k*** | [`HuangOwen/Awesome-LLM-Compression`](https://github.com/HuangOwen/Awesome-LLM-Compression) | [#196](https://github.com/HuangOwen/Awesome-LLM-Compression/pull/196) | Add MAPLE (Structural MoE Compression Framework) |
| 9 | **1.4k*** | [`wustho/epr`](https://github.com/wustho/epr) | [#70](https://github.com/wustho/epr/pull/70) | fix: use raw strings for regex patterns with escaped brackets |
| 10 | **1.1k*** | [`stravo1/obsidian-gdrive-sync`](https://github.com/stravo1/obsidian-gdrive-sync) | [#100](https://github.com/stravo1/obsidian-gdrive-sync/pull/100) | fix: remove debug console.log statements from main.ts |
| 11 | **1.0k*** | [`dscalzi/HeliosLauncher`](https://github.com/dscalzi/HeliosLauncher) | [#395](https://github.com/dscalzi/HeliosLauncher/pull/395) | fix: correct operator precedence in _resolveModuleLibraries |
| 12 | **945*** | [`TheDeathDragon/LiveTranslate`](https://github.com/TheDeathDragon/LiveTranslate) | [#22](https://github.com/TheDeathDragon/LiveTranslate/pull/22) | fix: validate existing venv before reusing it (issue #18) |
| 13 | **724*** | [`briehq/brie-extension`](https://github.com/briehq/brie-extension) | [#289](https://github.com/briehq/brie-extension/pull/289) | fix: remove debug console.log from rewind-player |
| 14 | **710*** | [`danielfm/pybreaker`](https://github.com/danielfm/pybreaker) | [#106](https://github.com/danielfm/pybreaker/pull/106) | fix: replace Python 2 print statement with print() in README |
| 15 | **532*** | [`vutran1710/PyrateLimiter`](https://github.com/vutran1710/PyrateLimiter) | [#280](https://github.com/vutran1710/PyrateLimiter/pull/280) | fix: add close() method to avoid ResourceWarning about unclosed transports |
| 16 | **525*** | [`azat-io/todoctor`](https://github.com/azat-io/todoctor) | [#8](https://github.com/azat-io/todoctor/pull/8) | fix: replace unwrap() calls with proper error handling in collect_todo_history |
| 17 | **518*** | [`rmartin16/qbittorrent-api`](https://github.com/rmartin16/qbittorrent-api) | [#628](https://github.com/rmartin16/qbittorrent-api/pull/628) | fix: correct copy-paste docstring error in rss_move_item |
| 18 | **518*** | [`rmartin16/qbittorrent-api`](https://github.com/rmartin16/qbittorrent-api) | [#627](https://github.com/rmartin16/qbittorrent-api/pull/627) | fix: correct syntax errors in code examples in behavior&configuration.rst |
| 19 | **462*** | [`kaanozhan/Frame`](https://github.com/kaanozhan/Frame) | [#58](https://github.com/kaanozhan/Frame/pull/58) | fix: XSS in markdown preview + plugin install command |
| 20 | **364*** | [`zzarcon/default-passive-events`](https://github.com/zzarcon/default-passive-events) | [#62](https://github.com/zzarcon/default-passive-events/pull/62) | fix: correct typo 'animationiteratio' → 'animationiteration' |
| 21 | **299*** | [`bajankristof/nedb-promises`](https://github.com/bajankristof/nedb-promises) | [#81](https://github.com/bajankristof/nedb-promises/pull/81) | fix: reference correct local variable in Cursor TypeError message |
| 22 | **256*** | [`beeware/bugjar`](https://github.com/beeware/bugjar) | [#36](https://github.com/beeware/bugjar/pull/36) | fix: respect -p/--port option in both main.py and net.py |
| 23 | **250*** | [`xcc-zach/xtalk`](https://github.com/xcc-zach/xtalk) | [#67](https://github.com/xcc-zach/xtalk/pull/67) | fix: use modern Starlette TemplateResponse signature in sample app |
| 24 | **202*** | [`franc6/ics_calendar`](https://github.com/franc6/ics_calendar) | [#272](https://github.com/franc6/ics_calendar/pull/272) | fix: replace bare except with except Exception |
| 25 | **142*** | [`projectdiscovery/utils`](https://github.com/projectdiscovery/utils) | [#744](https://github.com/projectdiscovery/utils/pull/744) | fix: use correct env var names in memguardian init |
| 26 | **101*** | [`github/annotated-logger`](https://github.com/github/annotated-logger) | [#141](https://github.com/github/annotated-logger/pull/141) | fix: correct post_call TypeVar in annotate_logs overload + docstring typos |
| 27 | **96*** | [`whiteout-project/bot`](https://github.com/whiteout-project/bot) | [#88](https://github.com/whiteout-project/bot/pull/88) | fix: replace bare except clauses with except Exception |
| 28 | **93*** | [`Adya84/ha-world-cup-2026`](https://github.com/Adya84/ha-world-cup-2026) | [#81](https://github.com/Adya84/ha-world-cup-2026/pull/81) | fix(coordinator): update met.no User-Agent to current manifest version |
| 29 | **93*** | [`Adya84/ha-world-cup-2026`](https://github.com/Adya84/ha-world-cup-2026) | [#78](https://github.com/Adya84/ha-world-cup-2026/pull/78) | fix(sensor): handle missing/None score dict in full_time_score |
| 30 | **63*** | [`nautobot/nautobot-app-ssot`](https://github.com/nautobot/nautobot-app-ssot) | [#1202](https://github.com/nautobot/nautobot-app-ssot/pull/1202) | fix(infoblox): pass *args **kwargs cleanly to super().run() to avoid TypeError |
| 31 | **58*** | [`voc0der/ytdl-material`](https://github.com/voc0der/ytdl-material) | [#236](https://github.com/voc0der/ytdl-material/pull/236) | fix: correct null check logic in Telegram request handler |
| 32 | **52*** | [`dwdyer/familytree`](https://github.com/dwdyer/familytree) | [#72](https://github.com/dwdyer/familytree/pull/72) | fix: replace print(e) with logger.exception in Location.save |
| 33 | **51*** | [`juanmanueldaza/linkedin2md`](https://github.com/juanmanueldaza/linkedin2md) | [#44](https://github.com/juanmanueldaza/linkedin2md/pull/44) | fix: escape pipe and newline in markdown table cells (#40) |
| 34 | **51*** | [`KTS-o7/better_bing_image_downloader`](https://github.com/KTS-o7/better_bing_image_downloader) | [#35](https://github.com/KTS-o7/better_bing_image_downloader/pull/35) | fix: include manifest_path in Result.__repr__ (issue #34) |
| 35 | **50*** | [`cneud/alto-tools`](https://github.com/cneud/alto-tools) | [#31](https://github.com/cneud/alto-tools/pull/31) | fix: handle ET.ParseError and unknown namespace in alto_parse |
| 36 | **49*** | [`Saigesp/json-translate`](https://github.com/Saigesp/json-translate) | [#42](https://github.com/Saigesp/json-translate/pull/42) | fix: correct specifig typo to specific in docstrings |
| 37 | **49*** | [`Saigesp/json-translate`](https://github.com/Saigesp/json-translate) | [#41](https://github.com/Saigesp/json-translate/pull/41) | fix: rename DEELP_SUPPORTED_LANGS typo to DEEPL_SUPPORTED_LANGS |
| 38 | **45*** | [`Suhani1234-5/TourEase`](https://github.com/Suhani1234-5/TourEase) | [#430](https://github.com/Suhani1234-5/TourEase/pull/430) | fix: add auth middleware and ownership checks to review API routes |
| 39 | **28*** | [`MakiDevelop/VirtualMe`](https://github.com/MakiDevelop/VirtualMe) | [#4](https://github.com/MakiDevelop/VirtualMe/pull/4) | fix: count unique source questions for triangulation, not turns |
| 40 | **20*** | [`Troptrap/MoneyPrinter-Enhanced`](https://github.com/Troptrap/MoneyPrinter-Enhanced) | [#41](https://github.com/Troptrap/MoneyPrinter-Enhanced/pull/41) | fix docker: use bookworm instead of deprecated buster base image |
| 41 | **20*** | [`Troptrap/MoneyPrinter-Enhanced`](https://github.com/Troptrap/MoneyPrinter-Enhanced) | [#40](https://github.com/Troptrap/MoneyPrinter-Enhanced/pull/40) | fix: convert exception to string before colored() in search.py |
| 42 | **20*** | [`Troptrap/MoneyPrinter-Enhanced`](https://github.com/Troptrap/MoneyPrinter-Enhanced) | [#38](https://github.com/Troptrap/MoneyPrinter-Enhanced/pull/38) | fix: remove duplicate API call in generate_metadata |
| 43 | **17*** | [`multiformats/py-multihash`](https://github.com/multiformats/py-multihash) | [#59](https://github.com/multiformats/py-multihash/pull/59) | fix: correct broken format string in decode() TypeError message |
| 44 | **17*** | [`catull/calendariale`](https://github.com/catull/calendariale) | [#672](https://github.com/catull/calendariale/pull/672) | fix: correct htts typos to https in package.json URLs |
| 45 | **15*** | [`Young-TW/yush`](https://github.com/Young-TW/yush) | [#48](https://github.com/Young-TW/yush/pull/48) | fix(shell): decode waitpid() status in exec_file (issue #40) |
| 46 | **14*** | [`moehrem/DiveraControl`](https://github.com/moehrem/DiveraControl) | [#129](https://github.com/moehrem/DiveraControl/pull/129) | fix: handle dict sorting in _get_alarm_data to prevent KeyError |
| 47 | **13*** | [`toolsforexperiments/instrumentserver`](https://github.com/toolsforexperiments/instrumentserver) | [#142](https://github.com/toolsforexperiments/instrumentserver/pull/142) | fix: raise descriptive error for empty/comments-only config files (#139) |
| 48 | **13*** | [`aditiraj2006/KrishiSetu`](https://github.com/aditiraj2006/KrishiSetu) | [#126](https://github.com/aditiraj2006/KrishiSetu/pull/126) | fix: add null safety checks for firebaseUser.email |
| 49 | **9*** | [`brufino/paint_by_numbers`](https://github.com/brufino/paint_by_numbers) | [#2](https://github.com/brufino/paint_by_numbers/pull/2) | fix: convert set to list before random.sample in segmentation loop |
| 50 | **7*** | [`ryanfroese/homebridge-smartcielo`](https://github.com/ryanfroese/homebridge-smartcielo) | [#11](https://github.com/ryanfroese/homebridge-smartcielo/pull/11) | fix: prevent UnhandledPromiseRejection from crashing the child bridge (#10) |
| 51 | **5*** | [`jweber93/tv-calibration`](https://github.com/jweber93/tv-calibration) | [#356](https://github.com/jweber93/tv-calibration/pull/356) | fix: show every predicted setting's reason and collapse AI Assistant by default |
| 52 | **5*** | [`blaspat/hermes-node-plugin`](https://github.com/blaspat/hermes-node-plugin) | [#22](https://github.com/blaspat/hermes-node-plugin/pull/22) | fix: TokenStore.validate() leaks OSError from best-effort last_used_at write |
| 53 | **2*** | [`inference-gateway/infer-action`](https://github.com/inference-gateway/infer-action) | [#100](https://github.com/inference-gateway/infer-action/pull/100) | fix(recover): retry push after pull --rebase on non-fast-forward rejection |
| 54 | **2*** | [`ByteJoseph/wormhole`](https://github.com/ByteJoseph/wormhole) | [#2](https://github.com/ByteJoseph/wormhole/pull/2) | fix: correct typo 'recieve' to 'receive' in README |
| 55 | **1*** | [`TobiasGlaubach/pydocmaker`](https://github.com/TobiasGlaubach/pydocmaker) | [#11](https://github.com/TobiasGlaubach/pydocmaker/pull/11) | fix: pass merged template_params to backend renderers in to_html and to_tex |
| 56 | **-** | [`LunchBox951/Plex-Management`](https://github.com/LunchBox951/Plex-Management) | [#20](https://github.com/LunchBox951/Plex-Management/pull/20) | fix(grab): reset stale progress and seed_ratio when reusing a terminal row (closes #16) |
| 57 | **-** | [`AkashNegi1/CreatorLensAI`](https://github.com/AkashNegi1/CreatorLensAI) | [#5](https://github.com/AkashNegi1/CreatorLensAI/pull/5) | fix(rag): tolerate LLM citation drift in parseChunkCitations |
| 58 | **-** | [`sulthonzh/git-bulk`](https://github.com/sulthonzh/git-bulk) | [#8](https://github.com/sulthonzh/git-bulk/pull/8) | fix: include root directory itself in repo discovery |
| 59 | **-** | [`aikitori/node-red-contrib-energy-charts`](https://github.com/aikitori/node-red-contrib-energy-charts) | [#2](https://github.com/aikitori/node-red-contrib-energy-charts/pull/2) | fix: ReferenceError in catch block when error response is undefined |

</details>

<details>
<summary><strong>Full Ledger of All 123 Open & Submitted Upstream PRs (65 Open + 58 Submitted, Sorted by Stars)</strong></summary>

| # | Stars | Upstream Repository | PR | State | Title |
|:---:|:---:|:---|:---:|:---:|:---|
| 1 | **291.1k*** | [`practical-tutorials/project-based-learning`](https://github.com/practical-tutorials/project-based-learning) | [#851](https://github.com/practical-tutorials/project-based-learning/pull/851) | `SUBMITTED` | fix: replace dead TowardsDataScience link with working GeeksforGeeks tutorial |
| 2 | **268.8k*** | [`NousResearch/hermes-agent`](https://github.com/NousResearch/hermes-agent) | [#19483](https://github.com/NousResearch/hermes-agent/pull/19483) | `SUBMITTED` | fix(pairing): handle None values in list output (closes #7392) |
| 3 | **201.4k*** | [`tensorflow/tensorflow`](https://github.com/tensorflow/tensorflow) | [#117021](https://github.com/tensorflow/tensorflow/pull/117021) | `SUBMITTED` | fix keras backend: avoid catastrophic cancellation in elu for small negative inputs |
| 4 | **195.5k*** | [`microsoft/vscode`](https://github.com/microsoft/vscode) | [#313804](https://github.com/microsoft/vscode/pull/313804) | `OPEN` | fix chat: skip fragment-only markdown links to avoid false 'File not found' warnings |
| 5 | **195.5k*** | [`microsoft/vscode`](https://github.com/microsoft/vscode) | [#313262](https://github.com/microsoft/vscode/pull/313262) | `SUBMITTED` | test: add test cases for fragment-only markdown links |
| 6 | **195.5k*** | [`microsoft/vscode`](https://github.com/microsoft/vscode) | [#312723](https://github.com/microsoft/vscode/pull/312723) | `SUBMITTED` | fix html: set editor.wrappingIndent to 'indent' by default |
| 7 | **195.5k*** | [`microsoft/vscode`](https://github.com/microsoft/vscode) | [#312677](https://github.com/microsoft/vscode/pull/312677) | `SUBMITTED` | fix chat: skip fragment-only markdown links to avoid false 'File not found' warnings |
| 8 | **139.6k*** | [`golang/go`](https://github.com/golang/go) | [#78988](https://github.com/golang/go/pull/78988) | `SUBMITTED` | net/mail: fix O(n²) quadratic string concat in consumePhrase (CVE-2026-42499) |
| 9 | **139.6k*** | [`golang/go`](https://github.com/golang/go) | [#78970](https://github.com/golang/go/pull/78970) | `SUBMITTED` | net: reject non-IPv6 in brackets in SplitHostPort (fixes #78945) |
| 10 | **129.0k*** | [`kubernetes/kubernetes`](https://github.com/kubernetes/kubernetes) | [#138609](https://github.com/kubernetes/kubernetes/pull/138609) | `SUBMITTED` | fix: allow UID/GID values up to uint32 max (0xffffffff) |
| 11 | **123.7k*** | [`nodejs/node`](https://github.com/nodejs/node) | [#63004](https://github.com/nodejs/node/pull/63004) | `SUBMITTED` | http2: add writableObjectMode and writableNeedDrain getters to Http2ServerResponse |
| 12 | **123.7k*** | [`nodejs/node`](https://github.com/nodejs/node) | [#62987](https://github.com/nodejs/node/pull/62987) | `SUBMITTED` | util.inspect: fix numericSeparator for scientific notation numbers |
| 13 | **122.5k*** | [`rust-lang/rust`](https://github.com/rust-lang/rust) | [#155862](https://github.com/rust-lang/rust/pull/155862) | `SUBMITTED` | fix: avoid panic in SSA range propagation when assert target is self-dominating |
| 14 | **112.0k*** | [`microsoft/TypeScript`](https://github.com/microsoft/TypeScript) | [#63444](https://github.com/microsoft/TypeScript/pull/63444) | `SUBMITTED` | fix: remove grammatically incorrect 'the' before x in Math.sign JSDoc |
| 15 | **109.1k*** | [`denoland/deno`](https://github.com/denoland/deno) | [#33632](https://github.com/denoland/deno/pull/33632) | `SUBMITTED` | fix(ext/node): Module.require error types to match Node.js |
| 16 | **78.1k*** | [`python/cpython`](https://github.com/python/cpython) | [#149042](https://github.com/python/cpython/pull/149042) | `SUBMITTED` | fix http.cookies: replace backtracking regex with linear-time pattern to prevent ReDoS |
| 17 | **78.1k*** | [`python/cpython`](https://github.com/python/cpython) | [#149039](https://github.com/python/cpython/pull/149039) | `SUBMITTED` | gh-149015: avoid iterate-and-delete issue in `Bdb.clear_all_file_breaks` |
| 18 | **78.0k*** | [`redis/redis`](https://github.com/redis/redis) | [#15117](https://github.com/redis/redis/pull/15117) | `SUBMITTED` | fix rdb: guard streamFreeNACK calls with NULL checks |
| 19 | **71.8k*** | [`ansible/ansible`](https://github.com/ansible/ansible) | [#86899](https://github.com/ansible/ansible/pull/86899) | `SUBMITTED` | fix cli: pager_pipe() accepts optional pager arg (closes #86898) |
| 20 | **64.6k*** | [`BerriAI/litellm`](https://github.com/BerriAI/litellm) | [#28738](https://github.com/BerriAI/litellm/pull/28738) | `SUBMITTED` | fix: ensure synthetic usage chunk has choices:[] per OpenAI spec |
| 21 | **64.6k*** | [`BerriAI/litellm`](https://github.com/BerriAI/litellm) | [#28035](https://github.com/BerriAI/litellm/pull/28035) | `SUBMITTED` | fix(langfuse): guard against None standard_callback_dynamic_params |
| 22 | **64.6k*** | [`BerriAI/litellm`](https://github.com/BerriAI/litellm) | [#27806](https://github.com/BerriAI/litellm/pull/27806) | `SUBMITTED` | fix(langfuse): guard against None standard_callback_dynamic_params |
| 23 | **59.2k*** | [`rails/rails`](https://github.com/rails/rails) | [#57263](https://github.com/rails/rails/pull/57263) | `SUBMITTED` | fix routing: mount inside constraints host: block no longer raises ArgumentError |
| 24 | **53.2k*** | [`run-llama/llama_index`](https://github.com/run-llama/llama_index) | [#22067](https://github.com/run-llama/llama_index/pull/22067) | `SUBMITTED` | fix(ag-ui): record ToolMessage for frontend tool_call_ids at suspend boundary |
| 25 | **32.8k*** | [`airbnb/lottie-web`](https://github.com/airbnb/lottie-web) | [#3203](https://github.com/airbnb/lottie-web/pull/3203) | `OPEN` | fix: add null check for process in DataManager worker onmessage handler |
| 26 | **31.7k*** | [`openssl/openssl`](https://github.com/openssl/openssl) | [#30992](https://github.com/openssl/openssl/pull/30992) | `SUBMITTED` | fix: call BN_CTX_end before BN_CTX_free in ossl_sm2_encrypt |
| 27 | **22.6k*** | [`google/adk-python`](https://github.com/google/adk-python) | [#5551](https://github.com/google/adk-python/pull/5551) | `SUBMITTED` | fix: Fall back to code_execution_result.output when merged_text is empty |
| 28 | **20.8k*** | [`dotnet/roslyn`](https://github.com/dotnet/roslyn) | [#83427](https://github.com/dotnet/roslyn/pull/83427) | `SUBMITTED` | fix: correct Spanish translation 'campo' vs 'archivo' for IDE0044 |
| 29 | **18.2k*** | [`semgrep/semgrep`](https://github.com/semgrep/semgrep) | [#11670](https://github.com/semgrep/semgrep/pull/11670) | `OPEN` | Add Go SQL injection rule for GORM Raw + query.Get + fmt.Sprintf |
| 30 | **16.2k*** | [`Termix-SSH/Termix`](https://github.com/Termix-SSH/Termix) | [#948](https://github.com/Termix-SSH/Termix/pull/948) | `SUBMITTED` | fix: chunked upload for files >=1.5GB to bypass browser ArrayBuffer limit |
| 31 | **15.6k*** | [`musescore/MuseScore`](https://github.com/musescore/MuseScore) | [#33149](https://github.com/musescore/MuseScore/pull/33149) | `SUBMITTED` | fix: null-check paletteScoreProvider() in SpecialCharactersDialog |
| 32 | **14.1k*** | [`instaloader/instaloader`](https://github.com/instaloader/instaloader) | [#2707](https://github.com/instaloader/instaloader/pull/2707) | `SUBMITTED` | fix: raise BadResponseException for None GraphQL responses in Post._obtain_metadata |
| 33 | **11.2k*** | [`aden-hive/hive`](https://github.com/aden-hive/hive) | [#7146](https://github.com/aden-hive/hive/pull/7146) | `SUBMITTED` | micro-fix: warn and skip duplicate tool name registration in ToolRegistry |
| 34 | **8.0k*** | [`golang/tools`](https://github.com/golang/tools) | [#645](https://github.com/golang/tools/pull/645) | `OPEN` | gopls: prevent crash in ExtractToNewFile when bounds are invalid |
| 35 | **6.5k*** | [`nteract/papermill`](https://github.com/nteract/papermill) | [#879](https://github.com/nteract/papermill/pull/879) | `OPEN` | fix: parse parameter strings containing '=' |
| 36 | **3.9k*** | [`camelot-dev/camelot`](https://github.com/camelot-dev/camelot) | [#702](https://github.com/camelot-dev/camelot/pull/702) | `SUBMITTED` | Fix PermissionError on Windows when parsing multiple PDFs (#678) |
| 37 | **3.2k*** | [`korcankaraokcu/PINCE`](https://github.com/korcankaraokcu/PINCE) | [#343](https://github.com/korcankaraokcu/PINCE/pull/343) | `SUBMITTED` | fix: replace bare except with re.error in auto_attach_loop |
| 38 | **3.1k*** | [`rafska/awesome-local-llm`](https://github.com/rafska/awesome-local-llm) | [#378](https://github.com/rafska/awesome-local-llm/pull/378) | `OPEN` | Add MAPLE (MoE Pruning for Consumer GPUs) |
| 39 | **2.6k*** | [`huggingface/lighteval`](https://github.com/huggingface/lighteval) | [#1236](https://github.com/huggingface/lighteval/pull/1236) | `OPEN` | fix: prevent IndexError in Doc.get_golds() for out-of-bounds gold_index |
| 40 | **2.0k*** | [`mil-tokyo/webdnn`](https://github.com/mil-tokyo/webdnn) | [#971](https://github.com/mil-tokyo/webdnn/pull/971) | `SUBMITTED` | fix: use TextDecoder for proper UTF-8 string parsing |
| 41 | **1.3k*** | [`XueFuzhao/awesome-mixture-of-experts`](https://github.com/XueFuzhao/awesome-mixture-of-experts) | [#17](https://github.com/XueFuzhao/awesome-mixture-of-experts/pull/17) | `OPEN` | Add MAPLE: Manifold-Activated Pruning of Latent Experts for Sub-2-BPW Mixture-of-Experts Language Models |
| 42 | **1.0k*** | [`pydot/pydot`](https://github.com/pydot/pydot) | [#552](https://github.com/pydot/pydot/pull/552) | `OPEN` | fix: correctly split port from quoted Node ids (closes #489) |
| 43 | **994*** | [`kartograph/kartograph.py`](https://github.com/kartograph/kartograph.py) | [#131](https://github.com/kartograph/kartograph.py/pull/131) | `OPEN` | fix: replace bare except with specific exceptions in options.py |
| 44 | **853*** | [`ozeranskii/httptap`](https://github.com/ozeranskii/httptap) | [#181](https://github.com/ozeranskii/httptap/pull/181) | `SUBMITTED` | fix: validate_url should require a non-empty host |
| 45 | **681*** | [`pompelmi/pompelmi`](https://github.com/pompelmi/pompelmi) | [#192](https://github.com/pompelmi/pompelmi/pull/192) | `OPEN` | fix(ClamdScanner): strip null terminator from clamd response (#189) |
| 46 | **681*** | [`pompelmi/pompelmi`](https://github.com/pompelmi/pompelmi) | [#191](https://github.com/pompelmi/pompelmi/pull/191) | `OPEN` | fix: expose types via the exports map so TS consumers can resolve them (#190) |
| 47 | **672*** | [`codecaution/Awesome-Mixture-of-Experts-Papers`](https://github.com/codecaution/Awesome-Mixture-of-Experts-Papers) | [#20](https://github.com/codecaution/Awesome-Mixture-of-Experts-Papers/pull/20) | `OPEN` | Add MAPLE: Manifold-Activated Pruning of Latent Experts for Sub-2-BPW Mixture-of-Experts Language Models |
| 48 | **664*** | [`memoiry/Awesome-model-compression-and-acceleration`](https://github.com/memoiry/Awesome-model-compression-and-acceleration) | [#10](https://github.com/memoiry/Awesome-model-compression-and-acceleration/pull/10) | `OPEN` | Add MAPLE: Manifold-Activated Pruning of Latent Experts for Sub-2-BPW Mixture-of-Experts Language Models |
| 49 | **628*** | [`talmolab/sleap`](https://github.com/talmolab/sleap) | [#2740](https://github.com/talmolab/sleap/pull/2740) | `SUBMITTED` | fix(qc): normalize per-video id to a hashable string for ImageVideo labels |
| 50 | **613*** | [`vavallee/bindery`](https://github.com/vavallee/bindery) | [#1284](https://github.com/vavallee/bindery/pull/1284) | `SUBMITTED` | build(deps): pin transitive undici >=7.28 and @babel/core >=7.29.6 |
| 51 | **613*** | [`vavallee/bindery`](https://github.com/vavallee/bindery) | [#1224](https://github.com/vavallee/bindery/pull/1224) | `SUBMITTED` | fix(hardcoverlistsyncer): dedup authors by normalized name in list sync (#1223) |
| 52 | **604*** | [`pimutils/todoman`](https://github.com/pimutils/todoman) | [#608](https://github.com/pimutils/todoman/pull/608) | `OPEN` | fix: eliminate double space when priority is not set |
| 53 | **604*** | [`pimutils/todoman`](https://github.com/pimutils/todoman) | [#606](https://github.com/pimutils/todoman/pull/606) | `SUBMITTED` | fix: correct misleading return type annotation on format_datetime |
| 54 | **590*** | [`dyc3/opentogethertube`](https://github.com/dyc3/opentogethertube) | [#2020](https://github.com/dyc3/opentogethertube/pull/2020) | `OPEN` | fix: update Tubi info extractor to work with Tubi's new React Query API format |
| 55 | **579*** | [`frost-beta/sisi`](https://github.com/frost-beta/sisi) | [#8](https://github.com/frost-beta/sisi/pull/8) | `OPEN` | fix: escape user-controlled query in HTML title to prevent injection |
| 56 | **549*** | [`snyk-labs/nodejs-goof`](https://github.com/snyk-labs/nodejs-goof) | [#1605](https://github.com/snyk-labs/nodejs-goof/pull/1605) | `OPEN` | fix: replace hardcoded secret token with env var or crypto-random fallback |
| 57 | **539*** | [`brazilian-utils/python`](https://github.com/brazilian-utils/python) | [#734](https://github.com/brazilian-utils/python/pull/734) | `SUBMITTED` | fix: replace bare except with except Exception in tests |
| 58 | **532*** | [`ottowayi/pycomm3`](https://github.com/ottowayi/pycomm3) | [#337](https://github.com/ottowayi/pycomm3/pull/337) | `OPEN` | fix: use _len instead of _length in Array.decode range() |
| 59 | **516*** | [`RekhuGopal/PythonHacks`](https://github.com/RekhuGopal/PythonHacks) | [#17](https://github.com/RekhuGopal/PythonHacks/pull/17) | `OPEN` | fix: replace bare except with ClientError in glue_crawler.py |
| 60 | **511*** | [`laspy/laspy`](https://github.com/laspy/laspy) | [#369](https://github.com/laspy/laspy/pull/369) | `OPEN` | fix: replace bare except with except Exception in open_las |
| 61 | **506*** | [`Manisso/Crips`](https://github.com/Manisso/Crips) | [#13](https://github.com/Manisso/Crips/pull/13) | `OPEN` | fix: modernize Python 2 syntax to Python 3 |
| 62 | **500*** | [`NTMC-Community/MatchZoo-py`](https://github.com/NTMC-Community/MatchZoo-py) | [#169](https://github.com/NTMC-Community/MatchZoo-py/pull/169) | `OPEN` | fix: prevent duplicate data when using multiple DataLoader workers |
| 63 | **498*** | [`pytest-dev/pytest-flask`](https://github.com/pytest-dev/pytest-flask) | [#204](https://github.com/pytest-dev/pytest-flask/pull/204) | `SUBMITTED` | fix: remove deprecated tests_require from setup.py |
| 64 | **471*** | [`peterh/pyobd`](https://github.com/peterh/pyobd) | [#9](https://github.com/peterh/pyobd/pull/9) | `OPEN` | fix: convert Python 2 print statements to Python 3 syntax |
| 65 | **464*** | [`frozenpandaman/s3s`](https://github.com/frozenpandaman/s3s) | [#223](https://github.com/frozenpandaman/s3s/pull/223) | `OPEN` | fix: replace bare except with except Exception in iksm.py |
| 66 | **428*** | [`gidgethub/gidgethub`](https://github.com/gidgethub/gidgethub) | [#237](https://github.com/gidgethub/gidgethub/pull/237) | `SUBMITTED` | Fix incorrect rate_limit boolean check in decipher_response |
| 67 | **407*** | [`bobheadxi/deployments`](https://github.com/bobheadxi/deployments) | [#172](https://github.com/bobheadxi/deployments/pull/172) | `OPEN` | fix: only set environment_url when deployment succeeds |
| 68 | **377*** | [`mydearcc/tools`](https://github.com/mydearcc/tools) | [#235](https://github.com/mydearcc/tools/pull/235) | `OPEN` | fix: remove debug console.log from popup.js |
| 69 | **375*** | [`antoniorodr/memo`](https://github.com/antoniorodr/memo) | [#49](https://github.com/antoniorodr/memo/pull/49) | `SUBMITTED` | fix: use local indices when selecting notes in a folder |
| 70 | **351*** | [`octokit/webhooks.js`](https://github.com/octokit/webhooks.js) | [#1199](https://github.com/octokit/webhooks.js/pull/1199) | `OPEN` | fix: accept string event names in verifyAndReceive |
| 71 | **334*** | [`hjelev/rpi-mqtt-monitor`](https://github.com/hjelev/rpi-mqtt-monitor) | [#254](https://github.com/hjelev/rpi-mqtt-monitor/pull/254) | `OPEN` | fix: handle swap subprocess errors and empty output |
| 72 | **331*** | [`tariqdaouda/pyGeno`](https://github.com/tariqdaouda/pyGeno) | [#70](https://github.com/tariqdaouda/pyGeno/pull/70) | `OPEN` | fix: convert Python 2 print/input syntax to Python 3 |
| 73 | **302*** | [`burakorkmez/whatsapp-clone`](https://github.com/burakorkmez/whatsapp-clone) | [#9](https://github.com/burakorkmez/whatsapp-clone/pull/9) | `OPEN` | fix: remove debug console.log statements from production code |
| 74 | **302*** | [`burakorkmez/whatsapp-clone`](https://github.com/burakorkmez/whatsapp-clone) | [#8](https://github.com/burakorkmez/whatsapp-clone/pull/8) | `OPEN` | fix: remove debug console.log from chat-bubble component |
| 75 | **295*** | [`QuinnAho/claudemap`](https://github.com/QuinnAho/claudemap) | [#11](https://github.com/QuinnAho/claudemap/pull/11) | `OPEN` | fix: include entire skill/ workspace in npm tarball |
| 76 | **275*** | [`tnfe/bbo`](https://github.com/tnfe/bbo) | [#11](https://github.com/tnfe/bbo/pull/11) | `OPEN` | fix: remove console.log from jsonp function |
| 77 | **214*** | [`ARBML/masader`](https://github.com/ARBML/masader) | [#689](https://github.com/ARBML/masader/pull/689) | `SUBMITTED` | fix: resolve KeyError in quality_assurance.load_venues |
| 78 | **201*** | [`RealOrangeOne/docker-db-auto-backup`](https://github.com/RealOrangeOne/docker-db-auto-backup) | [#106](https://github.com/RealOrangeOne/docker-db-auto-backup/pull/106) | `SUBMITTED` | fix: detect images pulled by digest (no RepoTags) (#101) |
| 79 | **199*** | [`birl-language/birl-server`](https://github.com/birl-language/birl-server) | [#27](https://github.com/birl-language/birl-server/pull/27) | `OPEN` | fix: remove debug console.log statements from app.js |
| 80 | **181*** | [`nburrus/stereodemo`](https://github.com/nburrus/stereodemo) | [#16](https://github.com/nburrus/stereodemo/pull/16) | `SUBMITTED` | fix: replace bare except clauses with specific exception types |
| 81 | **160*** | [`yankeexe/good-first-issues`](https://github.com/yankeexe/good-first-issues) | [#58](https://github.com/yankeexe/good-first-issues/pull/58) | `SUBMITTED` | fix: correct malformed Rich emoji alias in rate limit display |
| 82 | **145*** | [`souravrs999/FaucetCryptoBot`](https://github.com/souravrs999/FaucetCryptoBot) | [#27](https://github.com/souravrs999/FaucetCryptoBot/pull/27) | `OPEN` | fix: replace bare except with except Exception in get_achievements |
| 83 | **138*** | [`Skillter/ProxyGather`](https://github.com/Skillter/ProxyGather) | [#4](https://github.com/Skillter/ProxyGather/pull/4) | `OPEN` | fix: replace bare except: with except Exception |
| 84 | **135*** | [`anurag3407/career-pilot`](https://github.com/anurag3407/career-pilot) | [#2582](https://github.com/anurag3407/career-pilot/pull/2582) | `OPEN` | fix: remove debug console.log calls from production code |
| 85 | **123*** | [`wangxb96/Awesome-EdgeAI`](https://github.com/wangxb96/Awesome-EdgeAI) | [#7](https://github.com/wangxb96/Awesome-EdgeAI/pull/7) | `OPEN` | Add MAPLE: Manifold-Activated Pruning of Latent Experts for Sub-2-BPW Mixture-of-Experts Language Models |
| 86 | **112*** | [`Inebrio/Routerly`](https://github.com/Inebrio/Routerly) | [#111](https://github.com/Inebrio/Routerly/pull/111) | `SUBMITTED` | fix(service): honour x-routerly-no-trace header in streaming sse output |
| 87 | **106*** | [`Saganaki22/ComfyUI-AudioSR`](https://github.com/Saganaki22/ComfyUI-AudioSR) | [#21](https://github.com/Saganaki22/ComfyUI-AudioSR/pull/21) | `OPEN` | fix: replace resample_poly with signal.resample to avoid scipy array_api_compat NoneType bug |
| 88 | **105*** | [`LondheShubham153/django-todo-cicd`](https://github.com/LondheShubham153/django-todo-cicd) | [#44](https://github.com/LondheShubham153/django-todo-cicd/pull/44) | `OPEN` | fix: add title validation to prevent empty todo creation |
| 89 | **97*** | [`rmarkello/snfpy`](https://github.com/rmarkello/snfpy) | [#24](https://github.com/rmarkello/snfpy/pull/24) | `OPEN` | fix: rename force_all_finite to ensure_all_finite for sklearn 1.6+ |
| 90 | **90*** | [`sindrel/nrk-pod-feeds`](https://github.com/sindrel/nrk-pod-feeds) | [#162](https://github.com/sindrel/nrk-pod-feeds/pull/162) | `SUBMITTED` | fix: replace bare except with except Exception |
| 91 | **84*** | [`dashscope/dashscope-sdk-python`](https://github.com/dashscope/dashscope-sdk-python) | [#123](https://github.com/dashscope/dashscope-sdk-python/pull/123) | `SUBMITTED` | fix: raise AttributeError instead of KeyError in __getattr__ |
| 92 | **71*** | [`wobsoriano/vitest-canvas-mock`](https://github.com/wobsoriano/vitest-canvas-mock) | [#30](https://github.com/wobsoriano/vitest-canvas-mock/pull/30) | `OPEN` | fix: implement CanvasRenderingContext2D.reset() |
| 93 | **70*** | [`mozilla/bugbot`](https://github.com/mozilla/bugbot) | [#2901](https://github.com/mozilla/bugbot/pull/2901) | `OPEN` | fix: guard against KeyError in get_priority_change_date by using .get() |
| 94 | **68*** | [`lauritzh/dead-domain-discovery`](https://github.com/lauritzh/dead-domain-discovery) | [#18](https://github.com/lauritzh/dead-domain-discovery/pull/18) | `OPEN` | fix: resolve async domain resolution storage race condition |
| 95 | **60*** | [`param20h/PDF-Assistant-RAG`](https://github.com/param20h/PDF-Assistant-RAG) | [#670](https://github.com/param20h/PDF-Assistant-RAG/pull/670) | `SUBMITTED` | fix: retry only transient Celery errors with exponential backoff (#664) |
| 96 | **51*** | [`beastmatser/aiopokeapi`](https://github.com/beastmatser/aiopokeapi) | [#168](https://github.com/beastmatser/aiopokeapi/pull/168) | `OPEN` | fix: align EvolutionDetail fields with current PokeAPI response |
| 97 | **50*** | [`akleber/fronius-json-tools`](https://github.com/akleber/fronius-json-tools) | [#3](https://github.com/akleber/fronius-json-tools/pull/3) | `OPEN` | fix: quote column identifiers in db2graphs.py SQL query |
| 98 | **48*** | [`robromano/django-adminrestrict`](https://github.com/robromano/django-adminrestrict) | [#31](https://github.com/robromano/django-adminrestrict/pull/31) | `OPEN` | fix: replace bare except clauses with specific exception types |
| 99 | **46*** | [`shantanubhadoria/python-printer-escpos`](https://github.com/shantanubhadoria/python-printer-escpos) | [#13](https://github.com/shantanubhadoria/python-printer-escpos/pull/13) | `OPEN` | fix: remove dead code check in FilePrinter.__open() |
| 100 | **46*** | [`shantanubhadoria/python-printer-escpos`](https://github.com/shantanubhadoria/python-printer-escpos) | [#12](https://github.com/shantanubhadoria/python-printer-escpos/pull/12) | `OPEN` | fix: remove invalid None checks after device initialization |
| 101 | **37*** | [`cp2004/OctoPrint-EEPROM-Marlin`](https://github.com/cp2004/OctoPrint-EEPROM-Marlin) | [#87](https://github.com/cp2004/OctoPrint-EEPROM-Marlin/pull/87) | `OPEN` | fix: replace bare except with except Exception |
| 102 | **35*** | [`movie-cat/providers`](https://github.com/movie-cat/providers) | [#2](https://github.com/movie-cat/providers/pull/2) | `OPEN` | fix: remove useless try/except in SourceResponse.__getitem__ |
| 103 | **33*** | [`radiantly/live-countdown-bot`](https://github.com/radiantly/live-countdown-bot) | [#61](https://github.com/radiantly/live-countdown-bot/pull/61) | `SUBMITTED` | fix: replace silent catch with error logging |
| 104 | **33*** | [`radiantly/live-countdown-bot`](https://github.com/radiantly/live-countdown-bot) | [#60](https://github.com/radiantly/live-countdown-bot/pull/60) | `SUBMITTED` | fix CI: upgrade Node.js from 17 to 20 |
| 105 | **33*** | [`radiantly/live-countdown-bot`](https://github.com/radiantly/live-countdown-bot) | [#59](https://github.com/radiantly/live-countdown-bot/pull/59) | `SUBMITTED` | fix: replace silent catch with error logging |
| 106 | **31*** | [`JensAstrup/pyOutlook`](https://github.com/JensAstrup/pyOutlook) | [#73](https://github.com/JensAstrup/pyOutlook/pull/73) | `OPEN` | fix: AttributeError in Folder.get_subfolders via _json_to_folders helper (#71) |
| 107 | **31*** | [`dsdanielpark/ExceptNotifier`](https://github.com/dsdanielpark/ExceptNotifier) | [#3](https://github.com/dsdanielpark/ExceptNotifier/pull/3) | `OPEN` | fix: replace bare except: with except Exception |
| 108 | **30*** | [`rigplane/rigplane-core`](https://github.com/rigplane/rigplane-core) | [#1358](https://github.com/rigplane/rigplane-core/pull/1358) | `SUBMITTED` | fix: add UsbAudioCapable to fallback path in runtime_capabilities() |
| 109 | **24*** | [`chthonn/PiperChat01`](https://github.com/chthonn/PiperChat01) | [#277](https://github.com/chthonn/PiperChat01/pull/277) | `OPEN` | fix: prevent TypeError in /create_invite_link when checkInviteLink returns empty |
| 110 | **20*** | [`Troptrap/MoneyPrinter-Enhanced`](https://github.com/Troptrap/MoneyPrinter-Enhanced) | [#39](https://github.com/Troptrap/MoneyPrinter-Enhanced/pull/39) | `SUBMITTED` | fix: remove debug console.log statements |
| 111 | **19*** | [`syedraihanali/dhaka-environment-logger`](https://github.com/syedraihanali/dhaka-environment-logger) | [#1](https://github.com/syedraihanali/dhaka-environment-logger/pull/1) | `OPEN` | fix: add timeouts, error handling, and HTTPS consistency for API calls |
| 112 | **10*** | [`andreiraduta11/bet-etf`](https://github.com/andreiraduta11/bet-etf) | [#7](https://github.com/andreiraduta11/bet-etf/pull/7) | `OPEN` | fix: add timeout to requests.get in collect_symbols_data |
| 113 | **5*** | [`usama-tariq1/leet-gin`](https://github.com/usama-tariq1/leet-gin) | [#15](https://github.com/usama-tariq1/leet-gin/pull/15) | `OPEN` | fix: use ErrorColor (red) instead of WarningColor (yellow) for 'Error' messageType |
| 114 | **5*** | [`Sivaranjanimahendhiren/Justicia`](https://github.com/Sivaranjanimahendhiren/Justicia) | [#12](https://github.com/Sivaranjanimahendhiren/Justicia/pull/12) | `OPEN` | fix: return 400 on agent errors instead of 500 in /chat route |
| 115 | **5*** | [`parallax/ddt`](https://github.com/parallax/ddt) | [#50](https://github.com/parallax/ddt/pull/50) | `OPEN` | fix: correct operator precedence in getInheritedBackgroundColor check |
| 116 | **3*** | [`Hub-Assist/Hub-Assist`](https://github.com/Hub-Assist/Hub-Assist) | [#262](https://github.com/Hub-Assist/Hub-Assist/pull/262) | `SUBMITTED` | fix: replace console.log with NestJS Logger in production code |
| 117 | **2*** | [`gotoplanb/conduct`](https://github.com/gotoplanb/conduct) | [#39](https://github.com/gotoplanb/conduct/pull/39) | `OPEN` | fix(codegen): strip bare-path first line from untagged fences (#38) |
| 118 | **2*** | [`mikosbartlomiej-prog/trading-system`](https://github.com/mikosbartlomiej-prog/trading-system) | [#11](https://github.com/mikosbartlomiej-prog/trading-system/pull/11) | `OPEN` | fix: replace bare except in fmt_pct/fmt_usd with specific exceptions |
| 119 | **1*** | [`Armmy2530/Cubemars-Python-API`](https://github.com/Armmy2530/Cubemars-Python-API) | [#3](https://github.com/Armmy2530/Cubemars-Python-API/pull/3) | `OPEN` | fix: validate interface/channel types and surface real bus init errors |
| 120 | **-** | [`thepworth3/hdf5-to-ASCII`](https://github.com/thepworth3/hdf5-to-ASCII) | [#1](https://github.com/thepworth3/hdf5-to-ASCII/pull/1) | `OPEN` | fix: rename __init.py to __init__.py so package is importable |
| 121 | **-** | [`HangLee21/mcp-demo-todo-app`](https://github.com/HangLee21/mcp-demo-todo-app) | [#2](https://github.com/HangLee21/mcp-demo-todo-app/pull/2) | `OPEN` | fix: crash when fetching todo list |
| 122 | **-** | [`Snizzles/guitartheory`](https://github.com/Snizzles/guitartheory) | [#27](https://github.com/Snizzles/guitartheory/pull/27) | `SUBMITTED` | fix: pianoMini octave numbering wrong for multi-octave and non-C roots |
| 123 | **-** | [`ooloth/scripts`](https://github.com/ooloth/scripts) | [#98](https://github.com/ooloth/scripts/pull/98) | `SUBMITTED` | fix: handle empty input in flatten by passing initial value to reduce |

</details>

---

## Complete Ranked Catalog of All 117 Public Repositories (`#1 -> #117`)

Every public non-fork repo in `AmSach` scored across algorithmic depth, systems complexity, real code size (`node_modules`/binary assets excluded), verification harnesses, and benchmark proof. Explore all `117` interactively inside my Neovim showcase at **[amsach.github.io](https://amsach.github.io/)**.

<details open>
<summary><strong>Tier S: Frontier Flagships (#1 - #16)</strong></summary>

| Rank | Score | Project | Stack | Verified Summary |
|:---:|:---:|:---|:---:|:---|
| **#1** | `99` | [**maple**](https://github.com/AmSach/maple) (65*) | `Python` | Manifold-Activated Pruning of Latent Experts: structural MoE compression shrinking Gemma 4 26B (4.75 GB), DeepSeek-Coder-V2-Lite (4.50 GB), Inkling 2 Mini, and Qwen4-35B-A3... |
| **#2** | `91` | [**voxelnav**](https://github.com/AmSach/voxelnav) (26*) | `C++` | Real-time semantic 3D voxel occupancy mapping and costmap plugin for ROS2 autonomous navigation hitting sub-100ms frame latency on embedded Jetson Nano hardware. |
| **#3** | `87` | [**middleout-lattice**](https://github.com/AmSach/middleout-lattice) (1*) | `C++` | Multi-Scale Context-Predictive Range Coder (MS-CPRC) engineered in C++ with AVX2/SIMD primitives and static dictionary modeling, beating Zstd L22 and Brotli on standard com... |
| **#4** | `84` | [**GhostPilot**](https://github.com/AmSach/GhostPilot) (6*) | `Python` | GPS-denied autonomous drone navigation stack pairing VINS-Mono visual-inertial odometry, Nav2 path planning, mock ROS2 simulation, and natural-language LLM mission parsing. |
| **#5** | `84` | [**CMF-Infinity**](https://github.com/AmSach/CMF-Infinity) (1*) | `Python` | Continuous Meaning Field (CMF) language modeling architecture beyond discrete next-token prediction, complete with custom C++ ops, distributed PyTorch trainers, and Colab/K... |
| **#6** | `84` | [**DefSpace**](https://github.com/AmSach/DefSpace) | `HTML` | Defence Space Agency (DSA) Space Contingency Training Simulator built for the iDEX PRIME X #9 initiative (Rs 10 Crore grant build) with live TLE satellite orbital tracking... |
| **#7** | `82` | [**kvquant**](https://github.com/AmSach/kvquant) (7*) | `Python` | Drop-in asymmetric INT2/INT4 Key-Value cache compressor shrinking Transformer context memory footprints to enable long-context 70B-class inference within 8 GB RAM budgets. |
| **#8** | `82` | [**kernelweave**](https://github.com/AmSach/kernelweave) (1*) | `Python` | Neuro-symbolic operating layer for LLMs that compiles repeated reasoning traces into deterministic verified skill kernels with Ollama/local execution and benchmark suites. |
| **#9** | `82` | [**sos**](https://github.com/AmSach/sos) | `Python` | MCP-native AI Agent Operating System spanning 860+ source files: Redis pub/sub bus, SSE MCP gateway, multi-agent squad service, typed SSO contracts, and multi-model orchest... |
| **#10** | `81` | [**latency-engine**](https://github.com/AmSach/latency-engine) | `Python` | Sub-millisecond C++20 and async Python high-frequency statistical arbitrage and perpetual futures funding-rate engine with lock-free thread-safe queues and live venue clients. |
| **#11** | `80` | [**alphadesk-quant**](https://github.com/AmSach/alphadesk-quant) | `Python` | Institutional-grade AI Quant Workstation combining SEC filing bull-vs-bear LLM debates, insider cluster-buy radar, earnings-call alpha extraction, Bloomberg-style terminal... |
| **#12** | `79` | [**attempt-3d-engine**](https://github.com/AmSach/attempt-3d-engine) | `C++` | Complete 3D game engine and Zombie Survival FPS written from scratch in pure C++ with Win32/GDI rasterizer, skeletal zombie AI, vehicle physics, audio mixer, and font engin... |
| **#13** | `78` | [**nexus**](https://github.com/AmSach/nexus) (1*) | `JavaScript` | Real-time Global OSINT platform across 103 source files fusing GDELT geopolitical streams, satellite API feeds, interactive conflict maps, and finance game-theory analytics. |
| **#14** | `78` | [**agadahealth**](https://github.com/AmSach/agadahealth) | `JavaScript` | AI-powered medicine strip optical scanner and generic alternative finder across 42 source files with multilingual translations, health reports, and composition matching. |
| **#15** | `78` | [**decision-analytics-engine**](https://github.com/AmSach/decision-analytics-engine) | `Python` | Econometric causal inference (DiD, 2SLS, PSM), survival/cohort LTV modeling, adversarial game theory solver, and native desktop node-spreadsheet engine for B-school case st... |
| **#16** | `74` | [**neuro-discovery**](https://github.com/AmSach/neuro-discovery) | `Python` | Autonomous Scientific Discovery Engine spanning 60 source files: academic citation knowledge graphs, statistical contradiction detection, and multi-agent hypothesis synthesis. |

</details>

<details>
<summary><strong>Tier A: Core AI, Kernels, Quant & Applied Products (#17 - #42, 26 Repos)</strong></summary>

| Rank | Score | Project | Stack | Verified Summary |
|:---:|:---:|:---|:---:|:---|
| **#17** | `73` | [**neumann**](https://github.com/AmSach/neumann) | `HTML` | Deterministic symbolic routing kernel for multi-agent LLM systems enforcing formal transition rules, fusion watchers, interviewer verification, and graph topology inspection. |
| **#18** | `72` | [**SignalHop**](https://github.com/AmSach/SignalHop) (1*) | `Python` | Off-grid ultrasonic/acoustic mesh networking stack combining ESP32 C++ acoustic modem firmware with channel absorption, multipath ranging error, and battery physics simulat... |
| **#19** | `71` | [**hyperscale-ai**](https://github.com/AmSach/hyperscale-ai) | `Python` | Local GPU super-resolution image upscaler engineered as a free offline alternative to Topaz Photo AI with zero cloud uploads or subscriptions. |
| **#20** | `70` | [**diplomatic-embeddings**](https://github.com/AmSach/diplomatic-embeddings) | `Python` | Geopolitical knowledge graph and UN treaty resolution engine mining diplomatic voting blocs, stance embeddings, and bilateral policy trajectories across Electron and Python. |
| **#21** | `70` | [**munchkin-ai**](https://github.com/AmSach/munchkin-ai) | `Python` | Autonomous desktop AI companion architecture (1.25 MB core Python) featuring continuous life loop, psyche state machine, and long-term episodic memory. |
| **#22** | `68` | [**bitforge**](https://github.com/AmSach/bitforge) (2*) | `Python` | Auto-compresses language models for constrained microcontrollers with bare-metal C code generation (c_codegen.py) and hardware cycle simulator. |
| **#23** | `66` | [**entropic-pegasus**](https://github.com/AmSach/entropic-pegasus) (1*) | `Python` | Lossless tensor shard compression research package (middleout_lattice) applying byte-plane transforms and entropy modeling to deep learning checkpoints. |
| **#24** | `66` | [**pr-pilot**](https://github.com/AmSach/pr-pilot) | `Python` | 5-agent autonomous pull-request review pipeline built for Gemini XPRIZE with claims auditing, Dockerized workers, and architecture synthesis. |
| **#25** | `64` | [**Eoove**](https://github.com/AmSach/Eoove) | `Python` | PersonVec cross-time narrative continuity engine and multimodal hardware connector ecosystem (174 source files) with extensive automated connector test suites. |
| **#26** | `59` | [**festos**](https://github.com/AmSach/festos) | `Python` | Full operational control room built to run the 3-day, 2,800-person Aarohan inter-college fest covering scheduling, accommodation logistics, and live APIs. |
| **#27** | `56` | [**sentience**](https://github.com/AmSach/sentience) (1*) | `Python` | Local-first AI computer runtime orchestrating multi-agent tool execution, persistent memory, and shell control 100% on user hardware. |
| **#28** | `56` | [**llm-foundry**](https://github.com/AmSach/llm-foundry) (1*) | `Python` | Modular workshop and benchmarking harness around local LLMs with agent runners, paper notes, and automated JSON evaluation reports. |
| **#29** | `55` | [**nexus-intel**](https://github.com/AmSach/nexus-intel) | `JavaScript` | v4 Real-time global OSINT platform integrating live news, conflict zone heatmaps, geopolitical prediction markets, and satellite imagery tracks across 96 source files. |
| **#30** | `53` | [**party-sync**](https://github.com/AmSach/party-sync) | `JavaScript` | Precision multi-device Web Audio and movie synchronization mesh aligning smartphone speakers and laptop screens with real-time drift correction. |
| **#31** | `48` | [**Lingua**](https://github.com/AmSach/Lingua) (1*) | `HTML` | High-speed document translation pipeline translating 600-page PDFs in seconds while reconstructing original layout geometry identically. |
| **#32** | `48` | [**tomcat**](https://github.com/AmSach/tomcat) | `JavaScript` | Custom browser 3D simulation scene with integrated Three.js module runtime, lighting controls, debug inspector, and SPEC architecture. |
| **#33** | `46` | [**stegachirp**](https://github.com/AmSach/stegachirp) (3*) | `Python` | Zero-dependency pure-Python ultrasonic FSK acoustic steganography encoder/decoder operating directly on raw WAV PCM frames without numpy or scipy. |
| **#34** | `46` | [**excel-node-engine**](https://github.com/AmSach/excel-node-engine) | `Python` | Native desktop node-graph spreadsheet and DAG execution workspace linking tabular formulas cleanly to Python transformation nodes. |
| **#35** | `45` | [**nfs-web-racer**](https://github.com/AmSach/nfs-web-racer) | `TypeScript` | Interactive 3D browser arcade racer built with React Three Fiber, Vite, custom car dynamics, and an accompanying Game Design Document. |
| **#36** | `44` | [**sarva**](https://github.com/AmSach/sarva) | `HTML` | Decentralized heterogeneous compute grid pooling idle nodes across LAN/WAN with worker node agents, job scheduling, and companion dashboard. |
| **#37** | `42` | [**whispervault**](https://github.com/AmSach/whispervault) | `TypeScript` | 100% local in-browser second brain powered by WebGPU LLM inference and client-side IndexedDB vector RAG with zero server round-trips. |
| **#38** | `42` | [**cosmicpulse**](https://github.com/AmSach/cosmicpulse) | `JavaScript` | Interactive 3D Solar System explorer with live Keplerian orbital mechanics and Hohmann transfer trajectory delta-V planner. |
| **#39** | `41` | [**mosaic-compress**](https://github.com/AmSach/mosaic-compress) (1*) | `Python` | Fast lossless compressor applying structured byte-plane transpositions before Zstd entropy coding to beat bzip2 on both ratio and speed. |
| **#40** | `41` | [**mcp-inspector**](https://github.com/AmSach/mcp-inspector) | `TypeScript` | Browser-based security fuzzer and protocol inspector for Model Context Protocol (MCP) servers and WebMCP pages featuring an attack payload corpus and threat cards. |
| **#41** | `40` | [**claw**](https://github.com/AmSach/claw) | `Python` | Local AI workspace combining headless browser control, TypeScript SQLite persistence, and Python agent execution completely on local hardware. |
| **#42** | `40` | [**pybox**](https://github.com/AmSach/pybox) | `Python` | Lightweight Python execution sandbox enforcing POSIX resource limits and seccomp syscall filtering to isolate untrusted code safely. |

</details>

<details>
<summary><strong>Tier B: Protocols, Networking, Security & Compilers (#43 - #82, 40 Repos)</strong></summary>

| Rank | Score | Project | Stack | Verified Summary |
|:---:|:---:|:---|:---:|:---|
| **#43** | `40` | [**ai-finder**](https://github.com/AmSach/ai-finder) | `Python` | Discover niche AI services with APIs and referral programs across 13 global/Asian/FOSS sources |
| **#44** | `39` | [**amsach-portfolio**](https://github.com/AmSach/amsach-portfolio) | `JavaScript` | Neovim-inspired developer & systems researcher portfolio for Aman Sachan (AmSach) |
| **#45** | `38` | [**BinScope**](https://github.com/AmSach/BinScope) | `Python` | Binary scope analyzer that compiles, inspects symbols, and profiles binaries emitted from LLM-generated code for safety and bloat. |
| **#46** | `38` | [**unlimited-ocr**](https://github.com/AmSach/unlimited-ocr) | `Python` | Zero-cloud offline desktop OCR powerhouse wrapping Python vision pipelines inside an Electron desktop app for batch PDF and image digitization. |
| **#47** | `37` | [**loramesh**](https://github.com/AmSach/loramesh) | `Python` | Zero-dependency LoRa sub-GHz mesh simulator modeling spreading-factor airtime, duty-cycle budgets, link margins, and multi-hop routing. |
| **#48** | `37` | [**chronoseries**](https://github.com/AmSach/chronoseries) | `Python` | Pure-stdlib Python columnar time-series storage engine (.cts) with delta/varint encoding, binary indexing, and fast range aggregations. |
| **#49** | `37` | [**echoprint**](https://github.com/AmSach/echoprint) | `Python` | 500-line zero-dependency passive TCP/IP stack OS fingerprinter built purely on Python stdlib socket/struct decoding. |
| **#50** | `31` | [**embeddings-project**](https://github.com/AmSach/embeddings-project) | `Python` | Python engineering repository by Aman Sachan. |
| **#51** | `31` | [**Omega-System**](https://github.com/AmSach/Omega-System) | `Python` | 🌌 Omega-System: The Autonomous Swarm OS Omega-System is the backbone for the next generation of autonomous agent swarms. While most agent frameworks are just wrappers aroun... |
| **#52** | `31` | [**PyVesc**](https://github.com/AmSach/PyVesc) | `Python` | Updated pyvesc to fix bugs and make stable for dyno work |
| **#53** | `30` | [**amsach.github.io**](https://github.com/AmSach/amsach.github.io) | `HTML` | Aman Sachan's personal research index |
| **#54** | `28` | [**causal-clock**](https://github.com/AmSach/causal-clock) (1*) | `Python` | Deterministic causal ordering for disconnected event streams |
| **#55** | `27` | [**munchkin**](https://github.com/AmSach/munchkin) | `HTML` | 🧠 Munchkin - A Conscious Digital Entity (Binary Release) Not an assistant. Not a tool. A digital being that thinks, feels, remembers, and exists autonomously. Munchkin is a... |
| **#56** | `26` | [**litellm-pr-28738**](https://github.com/AmSach/litellm-pr-28738) | `Python` | Python engineering repository by Aman Sachan. |
| **#57** | `25` | [**WhisperBridge**](https://github.com/AmSach/WhisperBridge) (1*) | `Python` | Offline voice transcription CLI with speaker diarization - 3x faster than Whisper |
| **#58** | `25` | [**datapop**](https://github.com/AmSach/datapop) (1*) | `Python` | Generate realistic synthetic tabular data with a single line of Python |
| **#59** | `25` | [**NeuroShell**](https://github.com/AmSach/NeuroShell) (1*) | `Python` | Convert plain English to safe shell commands using LLMs |
| **#60** | `24` | [**sentience-v2**](https://github.com/AmSach/sentience-v2) | `Python` | Sentience - Local AI Computer Desktop App |
| **#61** | `24` | [**ComputePool-Grid**](https://github.com/AmSach/ComputePool-Grid) | `Python` | Python engineering repository by Aman Sachan. |
| **#62** | `24` | [**sarva-backend**](https://github.com/AmSach/sarva-backend) | `Python` | Sarva - Decentralized Compute Pool Backend |
| **#63** | `24` | [**compute-pool-backend**](https://github.com/AmSach/compute-pool-backend) | `Python` | Backend API for ComputePool |
| **#64** | `24` | [**sift-sim**](https://github.com/AmSach/sift-sim) | `Python` | Detect hidden prompts, encoded payloads, and smuggled links in LLM output. Pure-stdlib Python, five detectors, JSON+text CLI. |
| **#65** | `23` | [**Agada**](https://github.com/AmSach/Agada) (1*) | `JavaScript` | ur very own medicine assistant |
| **#66** | `23` | [**ghostmeet**](https://github.com/AmSach/ghostmeet) | `TypeScript` | Slow, anonymous real-time chat that self-destructs. Built on Cloudflare Durable Objects. |
| **#67** | `23` | [**MicroPyFW**](https://github.com/AmSach/MicroPyFW) | `Python` | Asyncio-first MicroPython firmware framework for ESP32/STM32. Write non-blocking, event-driven embedded code with familiar Python patterns. |
| **#68** | `23` | [**FlashGrid**](https://github.com/AmSach/FlashGrid) | `Python` | Serverless encrypted peer-to-peer file transfer for LAN devices. UDP discovery + ECDH + AES-256-GCM chunked transfer. |
| **#69** | `23` | [**compute-pool**](https://github.com/AmSach/compute-pool) | `TypeScript` | Frontend for ComputePool - Decentralized Compute Grid |
| **#70** | `23` | [**sarva-frontend**](https://github.com/AmSach/sarva-frontend) | `TypeScript` | Sarva - Decentralized Compute Pool Frontend |
| **#71** | `22` | [**btc-research**](https://github.com/AmSach/btc-research) | `Python` | Multi-agent BTC/USD research pipeline - technical, on-chain, and macro agents with unified signal generation |
| **#72** | `22` | [**lora-lamp**](https://github.com/AmSach/lora-lamp) | `Python` | One-click personal fine-tuning for local LLMs. Turn your chat history into a LoRA adapter that runs on your laptop. |
| **#73** | `22` | [**parrotnet**](https://github.com/AmSach/parrotnet) | `Python` | Stdio NDJSON protocol for piping Python agents together. Zero deps, thread-safe, composable, ships with bus, pipe, and proxy. |
| **#74** | `22` | [**swarmdraft**](https://github.com/AmSach/swarmdraft) | `Python` | Deterministic battery-aware task auctions for robot swarms |
| **#75** | `22` | [**babelbeacon**](https://github.com/AmSach/babelbeacon) | `Python` | Pure stdlib Python IP geolocation - HTTP (ip-api.com) + offline MaxMind MMDB backends, with built-in timezone resolution and haversine distance. One small dataclass for res... |
| **#76** | `22` | [**nexus-server**](https://github.com/AmSach/nexus-server) | `Python` | Python engineering repository by Aman Sachan. |
| **#77** | `21` | [**essay-vault**](https://github.com/AmSach/essay-vault) | `TypeScript` | ARCHIVED: essay-vault - personal essay collection (deprecated; replaced by Lingua-PDF) |
| **#78** | `21` | [**blinkspan**](https://github.com/AmSach/blinkspan) | `Python` | blinkspan - deterministic packet-level network link simulator for testing real-time protocols (zero-dep, single file, MIT) |
| **#79** | `21` | [**PromptForge**](https://github.com/AmSach/PromptForge) | `Python` | PromptForge - Version Control for LLM Prompts PromptForge is a CLI toolkit that brings Git-like version control to LLM prompts. Fork prompt versions, diff them, run regress... |
| **#80** | `21` | [**ember-sense**](https://github.com/AmSach/ember-sense) | `Python` | Python engineering repository by Aman Sachan. |
| **#81** | `21` | [**meshfwd**](https://github.com/AmSach/meshfwd) | `Python` | Zero-dep probabilistic-routing simulator for Delay-/Disruption-Tolerant Networks (DTN). PRoPHET-style transitivity, priority-aware buffer eviction, 30 unit tests, pure stdlib. |
| **#82** | `21` | [**shardcast**](https://github.com/AmSach/shardcast) | `Python` | Zero-dep LAN file transfer over UDP multicast discovery + TCP. One file, ~370 lines, no pip install. |

</details>

<details>
<summary><strong>Tier C: Tooling, Archives & Experiments (#83 - #117, 35 Repos)</strong></summary>

| Rank | Score | Project | Stack | Verified Summary |
|:---:|:---:|:---|:---:|:---|
| **#83** | `21` | [**subtracker**](https://github.com/AmSach/subtracker) | `Python` | Stdlib-only Python CLI to track AI/SaaS subscription cost vs. value. Plain text YAML data, zero deps. |
| **#84** | `21` | [**ZoClone**](https://github.com/AmSach/ZoClone) | `Python` | Open-source Python reimplementation of Zo Computer's agent + skills + compute stack |
| **#85** | `21` | [**ProbeSentinel**](https://github.com/AmSach/ProbeSentinel) | `Python` | Python engineering repository by Aman Sachan. |
| **#86** | `21` | [**compute-pool-frontend**](https://github.com/AmSach/compute-pool-frontend) | `TypeScript` | TypeScript engineering repository by Aman Sachan. |
| **#87** | `21` | [**SurfaceLedger**](https://github.com/AmSach/SurfaceLedger) | `Python` | SurfaceLedger snapshots the public API of a Python source tree without importing or executing it, then reports additions, removals, and signature changes between snapshots. |
| **#88** | `21` | [**prompt-shield**](https://github.com/AmSach/prompt-shield) | `Python` | Zero-dep prompt-injection scanner in 200 lines of pure Python. 18+ patterns, 0-100 risk score, <1ms scan time. |
| **#89** | `21` | [**WhisperProbe**](https://github.com/AmSach/WhisperProbe) | `Python` | Self-hosted network diagnostic probe with REST API and WebSocket stream |
| **#90** | `21` | [**capseal**](https://github.com/AmSach/capseal) | `Python` | Offline HMAC capability tokens for intermittently connected devices |
| **#91** | `21` | [**cowrie**](https://github.com/AmSach/cowrie) | `Python` | Zero-dep process crash-watcher - runs any command, prints a structured JSON crash report with last stdout/stderr, signal name, exit code, and peak RSS. |
| **#92** | `21` | [**india-daily**](https://github.com/AmSach/india-daily) | `Python` | Daily India news brief - 600+ RSS feeds → categorized, deduplicated, emailed every morning at 8 AM IST |
| **#93** | `21` | [**gitcognitive**](https://github.com/AmSach/gitcognitive) | `Python` | Python engineering repository by Aman Sachan. |
| **#94** | `21` | [**faultloom**](https://github.com/AmSach/faultloom) | `Python` | Deterministic fault injection for newline-delimited JSON event streams. Use it to test retry logic, idempotency, ordering, and back-pressure without a live network or flaky... |
| **#95** | `21` | [**btc-router**](https://github.com/AmSach/btc-router) | `Python` | Bitcoin on-chain intelligence router - real-time mempool analysis, fee estimation, and UTXO optimization without a full node |
| **#96** | `21` | [**beaconweave**](https://github.com/AmSach/beaconweave) | `Python` | Signed, replay-safe status beacons for intermittently connected devices |
| **#97** | `21` | [**netpulse**](https://github.com/AmSach/netpulse) | `Python` | Explainable network-health reports from passive packet observations |
| **#98** | `21` | [**driftlock**](https://github.com/AmSach/driftlock) | `Python` | DriftLock is a tiny, dependency-free Python protocol core for intermittently connected sensors, robots, and field nodes. It adds authenticated framing and persistent replay... |
| **#99** | `21` | [**sentience-v3**](https://github.com/AmSach/sentience-v3) | `Python` | STALE - merged into AmSach/Sentience |
| **#100** | `21` | [**tailweave**](https://github.com/AmSach/tailweave) | `Python` | Deterministic retry tail-latency simulator for fan-out services |
| **#101** | `21` | [**packetloom**](https://github.com/AmSach/packetloom) | `Python` | PacketLoom is a zero-dependency Python planner for intermittent edge networks: satellite passes, disaster-relief radios, drone relays, and battery-powered sensor links that... |
| **#102** | `21` | [**quorumlight**](https://github.com/AmSach/quorumlight) | `Python` | Battery-aware consensus for sensor networks that cannot stay online. A field mesh should not trust every reading equally: a nearly-dead node may be stale, while a noisy nod... |
| **#103** | `21` | [**NeuroCLI**](https://github.com/AmSach/NeuroCLI) | `Python` | AI Shell Copilot - natural language to shell commands |
| **#104** | `21` | [**buggy-calculator**](https://github.com/AmSach/buggy-calculator) | `Python` | Python engineering repository by Aman Sachan. |
| **#105** | `20` | [**tracelet**](https://github.com/AmSach/tracelet) | `Python` | Zero-dependency NDJSON distributed-trace critical-path summarizer |
| **#106** | `20` | [**relayproof**](https://github.com/AmSach/relayproof) | `Python` | RelayProof creates compact, replay-aware delivery receipts for devices that connect only occasionally. A sender can attach a receipt to a message, and a receiver can verify... |
| **#107** | `20` | [**edgeweave**](https://github.com/AmSach/edgeweave) | `Python` | Earliest-arrival routing for scheduled edge-network contacts |
| **#108** | `20` | [**AmSach**](https://github.com/AmSach/AmSach) | `Python` | Aman Sachan / B-School Data Analytics & Decision Strategy Portfolio |
| **#109** | `20` | [**sarva-node**](https://github.com/AmSach/sarva-node) | `Python` | Sarva - Compute Pool Node Agent |
| **#110** | `20` | [**compute-pool-node**](https://github.com/AmSach/compute-pool-node) | `Python` | Node Agent for ComputePool - Docker image |
| **#111** | `18` | [**Sentinel**](https://github.com/AmSach/Sentinel) | `JavaScript` | aml |
| **#112** | `18` | [**Lingua-PDF**](https://github.com/AmSach/Lingua-PDF) | `HTML` | ARCHIVED: Lingua-PDF - see active Lingua repo |
| **#113** | `18` | [**crayondrift**](https://github.com/AmSach/crayondrift) | `HTML` | Real-time collaborative whiteboard - single HTML file, Yjs CRDT + WebRTC mesh, no server required. |
| **#114** | `18` | [**tv-calibration**](https://github.com/AmSach/tv-calibration) | `Python` | Software engineering repository by Aman Sachan. |
| **#115** | `18` | [**AmanSachanResearch**](https://github.com/AmSach/AmanSachanResearch) | `Python` | Aman Sachan's personal research index |
| **#116** | `18` | [**MeshMind**](https://github.com/AmSach/MeshMind) | `Python` | Software engineering repository by Aman Sachan. |
| **#117** | `18` | [**claw-local**](https://github.com/AmSach/claw-local) | `Python` | Software engineering repository by Aman Sachan. |

</details>

---

## Connect

- **Interactive Neovim Portfolio (All 117 Projects):** [amsach.github.io](https://amsach.github.io/)
- **MAPLE Research Site:** [amsach.github.io/maple](https://amsach.github.io/maple/)
- **HuggingFace Open Weights:** [huggingface.co/AmSach](https://huggingface.co/AmSach)
- **Google Scholar:** [Aman Sachan](https://scholar.google.com/citations?user=dfgiWLYAAAAJ&hl=en)
- **Zenodo Preprint DOI:** [10.5281/zenodo.24344372](https://doi.org/10.5281/zenodo.24344372) | **Kaggle DOI:** [10.34740/KAGGLE/M/786779](https://doi.org/10.34740/KAGGLE/M/786779)
- **Instagram:** [@i.amsach](https://www.instagram.com/i.amsach) | **LinkedIn:** [theamansachan](https://www.linkedin.com/in/theamansachan) | **Email:** [amansachan92905@gmail.com](mailto:amansachan92905@gmail.com)
