<picture>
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

**117 public repos** · **59 merged upstream PRs** across 53 repos · **65 active open PRs** · **1083 contributions this year**. Ranked hardest-first below by technical complexity, architectural depth, and working benchmarks. Browse the full interactive Neovim portfolio at **[amsach.github.io](https://amsach.github.io/)**.

---

## Upstream Open Source (Sorted by Repo Scale)

### Merged Upstream PRs (`59` Merged across `53` Repos)

| Repo Stars | Upstream Repository | PR | Status | Fix / Contribution |
|:---:|:---|:---:|:---:|:---|
| **201.4k★** | [`tensorflow/tensorflow`](https://github.com/tensorflow/tensorflow) | [#117023](https://github.com/tensorflow/tensorflow/pull/117023) | `MERGED` | fix math_ops: use float64 for complex_abs in sign() to avoid underflow for small inputs |
| **20.9k★** | [`Chuyu-Team/Dism-Multi-language`](https://github.com/Chuyu-Team/Dism-Multi-language) | [#1185](https://github.com/Chuyu-Team/Dism-Multi-language/pull/1185) | `MERGED` | fix: correct 4 English typos in en.xml (issue #1184) |
| **3.9k★** | [`autokey/autokey`](https://github.com/autokey/autokey) | [#1168](https://github.com/autokey/autokey/pull/1168) | `MERGED` | fix: remove leftover debug print() calls in UnityLauncher.rebuild_menu |
| **3.3k★** | [`openags/paper-search-mcp`](https://github.com/openags/paper-search-mcp) | [#72](https://github.com/openags/paper-search-mcp/pull/72) | `MERGED` | fix: handle None fieldsOfStudy in Semantic Scholar parser |
| **3.3k★** | [`openags/paper-search-mcp`](https://github.com/openags/paper-search-mcp) | [#85](https://github.com/openags/paper-search-mcp/pull/85) | `MERGED` | fix: replace bare except: with except Exception: in iacr.py |
| **2.6k★** | [`thepowersgang/mrustc`](https://github.com/thepowersgang/mrustc) | [#413](https://github.com/thepowersgang/mrustc/pull/413) | `MERGED` | fix(scripts): use RuntimeError instead of bare string in demangle.py |
| **2.2k★** | [`bugsink/bugsink`](https://github.com/bugsink/bugsink) | [#382](https://github.com/bugsink/bugsink/pull/382) | `MERGED` | fix: prevent module name overlap with version using break-words and flex-wrap |
| **1.9k★** | [`HuangOwen/Awesome-LLM-Compression`](https://github.com/HuangOwen/Awesome-LLM-Compression) | [#196](https://github.com/HuangOwen/Awesome-LLM-Compression/pull/196) | `MERGED` | Add MAPLE (Structural MoE Compression Framework) |
| **1.4k★** | [`wustho/epr`](https://github.com/wustho/epr) | [#70](https://github.com/wustho/epr/pull/70) | `MERGED` | fix: use raw strings for regex patterns with escaped brackets |
| **1.1k★** | [`stravo1/obsidian-gdrive-sync`](https://github.com/stravo1/obsidian-gdrive-sync) | [#100](https://github.com/stravo1/obsidian-gdrive-sync/pull/100) | `MERGED` | fix: remove debug console.log statements from main.ts |
| **1.0k★** | [`dscalzi/HeliosLauncher`](https://github.com/dscalzi/HeliosLauncher) | [#395](https://github.com/dscalzi/HeliosLauncher/pull/395) | `MERGED` | fix: correct operator precedence in _resolveModuleLibraries |
| **945★** | [`TheDeathDragon/LiveTranslate`](https://github.com/TheDeathDragon/LiveTranslate) | [#22](https://github.com/TheDeathDragon/LiveTranslate/pull/22) | `MERGED` | fix: validate existing venv before reusing it (issue #18) |
| **724★** | [`briehq/brie-extension`](https://github.com/briehq/brie-extension) | [#289](https://github.com/briehq/brie-extension/pull/289) | `MERGED` | fix: remove debug console.log from rewind-player |
| **710★** | [`danielfm/pybreaker`](https://github.com/danielfm/pybreaker) | [#106](https://github.com/danielfm/pybreaker/pull/106) | `MERGED` | fix: replace Python 2 print statement with print() in README |
| **532★** | [`vutran1710/PyrateLimiter`](https://github.com/vutran1710/PyrateLimiter) | [#280](https://github.com/vutran1710/PyrateLimiter/pull/280) | `MERGED` | fix: add close() method to avoid ResourceWarning about unclosed transports |

### Notable Active Open PRs (`65` Open Upstream) & Discussions

| Repo Stars | Upstream Repository | PR | Status | Fix / Contribution |
|:---:|:---|:---:|:---:|:---|
| **195.5k★** | [`microsoft/vscode`](https://github.com/microsoft/vscode) | [#313804](https://github.com/microsoft/vscode/pull/313804) | `OPEN` | fix chat: skip fragment-only markdown links to avoid false 'File not found' warnings |
| **32.8k★** | [`airbnb/lottie-web`](https://github.com/airbnb/lottie-web) | [#3203](https://github.com/airbnb/lottie-web/pull/3203) | `OPEN` | fix: add null check for process in DataManager worker onmessage handler |
| **18.2k★** | [`semgrep/semgrep`](https://github.com/semgrep/semgrep) | [#11670](https://github.com/semgrep/semgrep/pull/11670) | `OPEN` | Add Go SQL injection rule for GORM Raw + query.Get + fmt.Sprintf |
| **8.0k★** | [`golang/tools`](https://github.com/golang/tools) | [#645](https://github.com/golang/tools/pull/645) | `OPEN` | gopls: prevent crash in ExtractToNewFile when bounds are invalid |
| **6.5k★** | [`nteract/papermill`](https://github.com/nteract/papermill) | [#879](https://github.com/nteract/papermill/pull/879) | `OPEN` | fix: parse parameter strings containing '=' |
| **3.1k★** | [`rafska/awesome-local-llm`](https://github.com/rafska/awesome-local-llm) | [#378](https://github.com/rafska/awesome-local-llm/pull/378) | `OPEN` | Add MAPLE (MoE Pruning for Consumer GPUs) |
| **2.6k★** | [`huggingface/lighteval`](https://github.com/huggingface/lighteval) | [#1236](https://github.com/huggingface/lighteval/pull/1236) | `OPEN` | fix: prevent IndexError in Doc.get_golds() for out-of-bounds gold_index |
| **1.3k★** | [`XueFuzhao/awesome-mixture-of-experts`](https://github.com/XueFuzhao/awesome-mixture-of-experts) | [#17](https://github.com/XueFuzhao/awesome-mixture-of-experts/pull/17) | `OPEN` | Add MAPLE: Manifold-Activated Pruning of Latent Experts for Sub-2-BPW Mixture-of-Experts Language Models |
| **1.0k★** | [`pydot/pydot`](https://github.com/pydot/pydot) | [#552](https://github.com/pydot/pydot/pull/552) | `OPEN` | fix: correctly split port from quoted Node ids (closes #489) |
| **994★** | [`kartograph/kartograph.py`](https://github.com/kartograph/kartograph.py) | [#131](https://github.com/kartograph/kartograph.py/pull/131) | `OPEN` | fix: replace bare except with specific exceptions in options.py |
| **681★** | [`pompelmi/pompelmi`](https://github.com/pompelmi/pompelmi) | [#191](https://github.com/pompelmi/pompelmi/pull/191) | `OPEN` | fix: expose types via the exports map so TS consumers can resolve them (#190) |
| **681★** | [`pompelmi/pompelmi`](https://github.com/pompelmi/pompelmi) | [#192](https://github.com/pompelmi/pompelmi/pull/192) | `OPEN` | fix(ClamdScanner): strip null terminator from clamd response (#189) |
| **100k+★** | [`ggml-org/llama.cpp`](https://github.com/ggml-org/llama.cpp) | [#31894](https://github.com/ggml-org/llama.cpp/discussions/31894) | `SHOWCASE` | MAPLE Sub-5GB Gemma 4 26B & DeepSeek-V2-Lite In-VRAM Inference Discussion |

<details>
<summary><strong>See all 59 merged upstream PRs (sorted by repo stars)</strong></summary>

| # | Stars | Upstream Repository | PR | Title |
|:---:|:---:|:---|:---:|:---|
| 1 | **201.4k★** | [`tensorflow/tensorflow`](https://github.com/tensorflow/tensorflow) | [#117023](https://github.com/tensorflow/tensorflow/pull/117023) | fix math_ops: use float64 for complex_abs in sign() to avoid underflow for small inputs |
| 2 | **20.9k★** | [`Chuyu-Team/Dism-Multi-language`](https://github.com/Chuyu-Team/Dism-Multi-language) | [#1185](https://github.com/Chuyu-Team/Dism-Multi-language/pull/1185) | fix: correct 4 English typos in en.xml (issue #1184) |
| 3 | **3.9k★** | [`autokey/autokey`](https://github.com/autokey/autokey) | [#1168](https://github.com/autokey/autokey/pull/1168) | fix: remove leftover debug print() calls in UnityLauncher.rebuild_menu |
| 4 | **3.3k★** | [`openags/paper-search-mcp`](https://github.com/openags/paper-search-mcp) | [#72](https://github.com/openags/paper-search-mcp/pull/72) | fix: handle None fieldsOfStudy in Semantic Scholar parser |
| 5 | **3.3k★** | [`openags/paper-search-mcp`](https://github.com/openags/paper-search-mcp) | [#85](https://github.com/openags/paper-search-mcp/pull/85) | fix: replace bare except: with except Exception: in iacr.py |
| 6 | **2.6k★** | [`thepowersgang/mrustc`](https://github.com/thepowersgang/mrustc) | [#413](https://github.com/thepowersgang/mrustc/pull/413) | fix(scripts): use RuntimeError instead of bare string in demangle.py |
| 7 | **2.2k★** | [`bugsink/bugsink`](https://github.com/bugsink/bugsink) | [#382](https://github.com/bugsink/bugsink/pull/382) | fix: prevent module name overlap with version using break-words and flex-wrap |
| 8 | **1.9k★** | [`HuangOwen/Awesome-LLM-Compression`](https://github.com/HuangOwen/Awesome-LLM-Compression) | [#196](https://github.com/HuangOwen/Awesome-LLM-Compression/pull/196) | Add MAPLE (Structural MoE Compression Framework) |
| 9 | **1.4k★** | [`wustho/epr`](https://github.com/wustho/epr) | [#70](https://github.com/wustho/epr/pull/70) | fix: use raw strings for regex patterns with escaped brackets |
| 10 | **1.1k★** | [`stravo1/obsidian-gdrive-sync`](https://github.com/stravo1/obsidian-gdrive-sync) | [#100](https://github.com/stravo1/obsidian-gdrive-sync/pull/100) | fix: remove debug console.log statements from main.ts |
| 11 | **1.0k★** | [`dscalzi/HeliosLauncher`](https://github.com/dscalzi/HeliosLauncher) | [#395](https://github.com/dscalzi/HeliosLauncher/pull/395) | fix: correct operator precedence in _resolveModuleLibraries |
| 12 | **945★** | [`TheDeathDragon/LiveTranslate`](https://github.com/TheDeathDragon/LiveTranslate) | [#22](https://github.com/TheDeathDragon/LiveTranslate/pull/22) | fix: validate existing venv before reusing it (issue #18) |
| 13 | **724★** | [`briehq/brie-extension`](https://github.com/briehq/brie-extension) | [#289](https://github.com/briehq/brie-extension/pull/289) | fix: remove debug console.log from rewind-player |
| 14 | **710★** | [`danielfm/pybreaker`](https://github.com/danielfm/pybreaker) | [#106](https://github.com/danielfm/pybreaker/pull/106) | fix: replace Python 2 print statement with print() in README |
| 15 | **532★** | [`vutran1710/PyrateLimiter`](https://github.com/vutran1710/PyrateLimiter) | [#280](https://github.com/vutran1710/PyrateLimiter/pull/280) | fix: add close() method to avoid ResourceWarning about unclosed transports |
| 16 | **525★** | [`azat-io/todoctor`](https://github.com/azat-io/todoctor) | [#8](https://github.com/azat-io/todoctor/pull/8) | fix: replace unwrap() calls with proper error handling in collect_todo_history |
| 17 | **518★** | [`rmartin16/qbittorrent-api`](https://github.com/rmartin16/qbittorrent-api) | [#627](https://github.com/rmartin16/qbittorrent-api/pull/627) | fix: correct syntax errors in code examples in behavior&configuration.rst |
| 18 | **518★** | [`rmartin16/qbittorrent-api`](https://github.com/rmartin16/qbittorrent-api) | [#628](https://github.com/rmartin16/qbittorrent-api/pull/628) | fix: correct copy-paste docstring error in rss_move_item |
| 19 | **462★** | [`kaanozhan/Frame`](https://github.com/kaanozhan/Frame) | [#58](https://github.com/kaanozhan/Frame/pull/58) | fix: XSS in markdown preview + plugin install command |
| 20 | **364★** | [`zzarcon/default-passive-events`](https://github.com/zzarcon/default-passive-events) | [#62](https://github.com/zzarcon/default-passive-events/pull/62) | fix: correct typo 'animationiteratio' → 'animationiteration' |
| 21 | **299★** | [`bajankristof/nedb-promises`](https://github.com/bajankristof/nedb-promises) | [#81](https://github.com/bajankristof/nedb-promises/pull/81) | fix: reference correct local variable in Cursor TypeError message |
| 22 | **256★** | [`beeware/bugjar`](https://github.com/beeware/bugjar) | [#36](https://github.com/beeware/bugjar/pull/36) | fix: respect -p/--port option in both main.py and net.py |
| 23 | **250★** | [`xcc-zach/xtalk`](https://github.com/xcc-zach/xtalk) | [#67](https://github.com/xcc-zach/xtalk/pull/67) | fix: use modern Starlette TemplateResponse signature in sample app |
| 24 | **202★** | [`franc6/ics_calendar`](https://github.com/franc6/ics_calendar) | [#272](https://github.com/franc6/ics_calendar/pull/272) | fix: replace bare except with except Exception |
| 25 | **142★** | [`projectdiscovery/utils`](https://github.com/projectdiscovery/utils) | [#744](https://github.com/projectdiscovery/utils/pull/744) | fix: use correct env var names in memguardian init |
| 26 | **101★** | [`github/annotated-logger`](https://github.com/github/annotated-logger) | [#141](https://github.com/github/annotated-logger/pull/141) | fix: correct post_call TypeVar in annotate_logs overload + docstring typos |
| 27 | **96★** | [`whiteout-project/bot`](https://github.com/whiteout-project/bot) | [#88](https://github.com/whiteout-project/bot/pull/88) | fix: replace bare except clauses with except Exception |
| 28 | **93★** | [`Adya84/ha-world-cup-2026`](https://github.com/Adya84/ha-world-cup-2026) | [#78](https://github.com/Adya84/ha-world-cup-2026/pull/78) | fix(sensor): handle missing/None score dict in full_time_score |
| 29 | **93★** | [`Adya84/ha-world-cup-2026`](https://github.com/Adya84/ha-world-cup-2026) | [#81](https://github.com/Adya84/ha-world-cup-2026/pull/81) | fix(coordinator): update met.no User-Agent to current manifest version |
| 30 | **63★** | [`nautobot/nautobot-app-ssot`](https://github.com/nautobot/nautobot-app-ssot) | [#1202](https://github.com/nautobot/nautobot-app-ssot/pull/1202) | fix(infoblox): pass *args **kwargs cleanly to super().run() to avoid TypeError |
| 31 | **58★** | [`voc0der/ytdl-material`](https://github.com/voc0der/ytdl-material) | [#236](https://github.com/voc0der/ytdl-material/pull/236) | fix: correct null check logic in Telegram request handler |
| 32 | **52★** | [`dwdyer/familytree`](https://github.com/dwdyer/familytree) | [#72](https://github.com/dwdyer/familytree/pull/72) | fix: replace print(e) with logger.exception in Location.save |
| 33 | **51★** | [`KTS-o7/better_bing_image_downloader`](https://github.com/KTS-o7/better_bing_image_downloader) | [#35](https://github.com/KTS-o7/better_bing_image_downloader/pull/35) | fix: include manifest_path in Result.__repr__ (issue #34) |
| 34 | **51★** | [`juanmanueldaza/linkedin2md`](https://github.com/juanmanueldaza/linkedin2md) | [#44](https://github.com/juanmanueldaza/linkedin2md/pull/44) | fix: escape pipe and newline in markdown table cells (#40) |
| 35 | **50★** | [`cneud/alto-tools`](https://github.com/cneud/alto-tools) | [#31](https://github.com/cneud/alto-tools/pull/31) | fix: handle ET.ParseError and unknown namespace in alto_parse |
| 36 | **49★** | [`Saigesp/json-translate`](https://github.com/Saigesp/json-translate) | [#41](https://github.com/Saigesp/json-translate/pull/41) | fix: rename DEELP_SUPPORTED_LANGS typo to DEEPL_SUPPORTED_LANGS |
| 37 | **49★** | [`Saigesp/json-translate`](https://github.com/Saigesp/json-translate) | [#42](https://github.com/Saigesp/json-translate/pull/42) | fix: correct specifig typo to specific in docstrings |
| 38 | **45★** | [`Suhani1234-5/TourEase`](https://github.com/Suhani1234-5/TourEase) | [#430](https://github.com/Suhani1234-5/TourEase/pull/430) | fix: add auth middleware and ownership checks to review API routes |
| 39 | **28★** | [`MakiDevelop/VirtualMe`](https://github.com/MakiDevelop/VirtualMe) | [#4](https://github.com/MakiDevelop/VirtualMe/pull/4) | fix: count unique source questions for triangulation, not turns |
| 40 | **20★** | [`Troptrap/MoneyPrinter-Enhanced`](https://github.com/Troptrap/MoneyPrinter-Enhanced) | [#38](https://github.com/Troptrap/MoneyPrinter-Enhanced/pull/38) | fix: remove duplicate API call in generate_metadata |
| 41 | **20★** | [`Troptrap/MoneyPrinter-Enhanced`](https://github.com/Troptrap/MoneyPrinter-Enhanced) | [#40](https://github.com/Troptrap/MoneyPrinter-Enhanced/pull/40) | fix: convert exception to string before colored() in search.py |
| 42 | **20★** | [`Troptrap/MoneyPrinter-Enhanced`](https://github.com/Troptrap/MoneyPrinter-Enhanced) | [#41](https://github.com/Troptrap/MoneyPrinter-Enhanced/pull/41) | fix docker: use bookworm instead of deprecated buster base image |
| 43 | **17★** | [`multiformats/py-multihash`](https://github.com/multiformats/py-multihash) | [#59](https://github.com/multiformats/py-multihash/pull/59) | fix: correct broken format string in decode() TypeError message |
| 44 | **17★** | [`catull/calendariale`](https://github.com/catull/calendariale) | [#672](https://github.com/catull/calendariale/pull/672) | fix: correct htts typos to https in package.json URLs |
| 45 | **15★** | [`Young-TW/yush`](https://github.com/Young-TW/yush) | [#48](https://github.com/Young-TW/yush/pull/48) | fix(shell): decode waitpid() status in exec_file (issue #40) |
| 46 | **14★** | [`moehrem/DiveraControl`](https://github.com/moehrem/DiveraControl) | [#129](https://github.com/moehrem/DiveraControl/pull/129) | fix: handle dict sorting in _get_alarm_data to prevent KeyError |
| 47 | **13★** | [`aditiraj2006/KrishiSetu`](https://github.com/aditiraj2006/KrishiSetu) | [#126](https://github.com/aditiraj2006/KrishiSetu/pull/126) | fix: add null safety checks for firebaseUser.email |
| 48 | **13★** | [`toolsforexperiments/instrumentserver`](https://github.com/toolsforexperiments/instrumentserver) | [#142](https://github.com/toolsforexperiments/instrumentserver/pull/142) | fix: raise descriptive error for empty/comments-only config files (#139) |
| 49 | **9★** | [`brufino/paint_by_numbers`](https://github.com/brufino/paint_by_numbers) | [#2](https://github.com/brufino/paint_by_numbers/pull/2) | fix: convert set to list before random.sample in segmentation loop |
| 50 | **7★** | [`ryanfroese/homebridge-smartcielo`](https://github.com/ryanfroese/homebridge-smartcielo) | [#11](https://github.com/ryanfroese/homebridge-smartcielo/pull/11) | fix: prevent UnhandledPromiseRejection from crashing the child bridge (#10) |
| 51 | **5★** | [`blaspat/hermes-node-plugin`](https://github.com/blaspat/hermes-node-plugin) | [#22](https://github.com/blaspat/hermes-node-plugin/pull/22) | fix: TokenStore.validate() leaks OSError from best-effort last_used_at write |
| 52 | **5★** | [`jweber93/tv-calibration`](https://github.com/jweber93/tv-calibration) | [#356](https://github.com/jweber93/tv-calibration/pull/356) | fix: show every predicted setting's reason and collapse AI Assistant by default |
| 53 | **2★** | [`ByteJoseph/wormhole`](https://github.com/ByteJoseph/wormhole) | [#2](https://github.com/ByteJoseph/wormhole/pull/2) | fix: correct typo 'recieve' to 'receive' in README |
| 54 | **2★** | [`inference-gateway/infer-action`](https://github.com/inference-gateway/infer-action) | [#100](https://github.com/inference-gateway/infer-action/pull/100) | fix(recover): retry push after pull --rebase on non-fast-forward rejection |
| 55 | **1★** | [`TobiasGlaubach/pydocmaker`](https://github.com/TobiasGlaubach/pydocmaker) | [#11](https://github.com/TobiasGlaubach/pydocmaker/pull/11) | fix: pass merged template_params to backend renderers in to_html and to_tex |
| 56 | **-** | [`aikitori/node-red-contrib-energy-charts`](https://github.com/aikitori/node-red-contrib-energy-charts) | [#2](https://github.com/aikitori/node-red-contrib-energy-charts/pull/2) | fix: ReferenceError in catch block when error response is undefined |
| 57 | **-** | [`AkashNegi1/CreatorLensAI`](https://github.com/AkashNegi1/CreatorLensAI) | [#5](https://github.com/AkashNegi1/CreatorLensAI/pull/5) | fix(rag): tolerate LLM citation drift in parseChunkCitations |
| 58 | **-** | [`sulthonzh/git-bulk`](https://github.com/sulthonzh/git-bulk) | [#8](https://github.com/sulthonzh/git-bulk/pull/8) | fix: include root directory itself in repo discovery |
| 59 | **-** | [`LunchBox951/Plex-Management`](https://github.com/LunchBox951/Plex-Management) | [#20](https://github.com/LunchBox951/Plex-Management/pull/20) | fix(grab): reset stale progress and seed_ratio when reusing a terminal row (closes #16) |

</details>

---

## Tier S: Flagship Systems & Deep Research (`#1 - #16`)

| Rank | Score | Project | Stack | What It Does |
|:---:|:---:|:---|:---:|:---|
| **#1** | `99` | [**maple**](https://github.com/AmSach/maple) (65★) | `Python` | Manifold-Activated Pruning of Latent Experts: structural MoE compression shrinking Gemma 4 26B (4.75 GB), DeepSeek-Coder-V2-Lite (4.50 GB), Inkling 2 Mini, and Qwen4-3... |
| **#2** | `91` | [**voxelnav**](https://github.com/AmSach/voxelnav) (26★) | `C++` | Real-time semantic 3D voxel occupancy mapping and costmap plugin for ROS2 autonomous navigation hitting sub-100ms frame latency on embedded Jetson Nano hardware. |
| **#3** | `87` | [**middleout-lattice**](https://github.com/AmSach/middleout-lattice) (1★) | `C++` | Multi-Scale Context-Predictive Range Coder (MS-CPRC) engineered in C++ with AVX2/SIMD primitives and static dictionary modeling, beating Zstd L22 and Brotli on standar... |
| **#4** | `84` | [**GhostPilot**](https://github.com/AmSach/GhostPilot) (6★) | `Python` | GPS-denied autonomous drone navigation stack pairing VINS-Mono visual-inertial odometry, Nav2 path planning, mock ROS2 simulation, and natural-language LLM mission par... |
| **#5** | `84` | [**CMF-Infinity**](https://github.com/AmSach/CMF-Infinity) (1★) | `Python` | Continuous Meaning Field (CMF) language modeling architecture beyond discrete next-token prediction, complete with custom C++ ops, distributed PyTorch trainers, and Co... |
| **#6** | `84` | [**DefSpace**](https://github.com/AmSach/DefSpace) | `HTML` | Defence Space Agency (DSA) Space Contingency Training Simulator built for the iDEX PRIME X #9 initiative (Rs 10 Crore grant build) with live TLE satellite orbital trac... |
| **#7** | `82` | [**kvquant**](https://github.com/AmSach/kvquant) (7★) | `Python` | Drop-in asymmetric INT2/INT4 Key-Value cache compressor shrinking Transformer context memory footprints to enable long-context 70B-class inference within 8 GB RAM budg... |
| **#8** | `82` | [**kernelweave**](https://github.com/AmSach/kernelweave) (1★) | `Python` | Neuro-symbolic operating layer for LLMs that compiles repeated reasoning traces into deterministic verified skill kernels with Ollama/local execution and benchmark sui... |
| **#9** | `82` | [**sos**](https://github.com/AmSach/sos) | `Python` | MCP-native AI Agent Operating System spanning 860+ source files: Redis pub/sub bus, SSE MCP gateway, multi-agent squad service, typed SSO contracts, and multi-model or... |
| **#10** | `81` | [**latency-engine**](https://github.com/AmSach/latency-engine) | `Python` | Sub-millisecond C++20 and async Python high-frequency statistical arbitrage and perpetual futures funding-rate engine with lock-free thread-safe queues and live venue... |
| **#11** | `80` | [**alphadesk-quant**](https://github.com/AmSach/alphadesk-quant) | `Python` | Institutional-grade AI Quant Workstation combining SEC filing bull-vs-bear LLM debates, insider cluster-buy radar, earnings-call alpha extraction, Bloomberg-style term... |
| **#12** | `79` | [**attempt-3d-engine**](https://github.com/AmSach/attempt-3d-engine) | `C++` | Complete 3D game engine and Zombie Survival FPS written from scratch in pure C++ with Win32/GDI rasterizer, skeletal zombie AI, vehicle physics, audio mixer, and font... |
| **#13** | `78` | [**nexus**](https://github.com/AmSach/nexus) (1★) | `JavaScript` | Real-time Global OSINT platform across 103 source files fusing GDELT geopolitical streams, satellite API feeds, interactive conflict maps, and finance game-theory anal... |
| **#14** | `78` | [**agadahealth**](https://github.com/AmSach/agadahealth) | `JavaScript` | AI-powered medicine strip optical scanner and generic alternative finder across 42 source files with multilingual translations, health reports, and composition matching. |
| **#15** | `78` | [**decision-analytics-engine**](https://github.com/AmSach/decision-analytics-engine) | `Python` | Econometric causal inference (DiD, 2SLS, PSM), survival/cohort LTV modeling, adversarial game theory solver, and native desktop node-spreadsheet engine for B-school ca... |
| **#16** | `74` | [**neuro-discovery**](https://github.com/AmSach/neuro-discovery) | `Python` | Autonomous Scientific Discovery Engine spanning 60 source files: academic citation knowledge graphs, statistical contradiction detection, and multi-agent hypothesis sy... |

---

## Tier A: Core AI, Kernels, Quant & Applied Products (`#17 - #42`, 26 Repos)

| Rank | Score | Project | Stack | What It Does |
|:---:|:---:|:---|:---:|:---|
| **#17** | `73` | [**neumann**](https://github.com/AmSach/neumann) | `HTML` | Deterministic symbolic routing kernel for multi-agent LLM systems enforcing formal transition rules, fusion watchers, interviewer verification, and graph topology insp... |
| **#18** | `72` | [**SignalHop**](https://github.com/AmSach/SignalHop) (1★) | `Python` | Off-grid ultrasonic/acoustic mesh networking stack combining ESP32 C++ acoustic modem firmware with channel absorption, multipath ranging error, and battery physics si... |
| **#19** | `71` | [**hyperscale-ai**](https://github.com/AmSach/hyperscale-ai) | `Python` | Local GPU super-resolution image upscaler engineered as a free offline alternative to Topaz Photo AI with zero cloud uploads or subscriptions. |
| **#20** | `70` | [**diplomatic-embeddings**](https://github.com/AmSach/diplomatic-embeddings) | `Python` | Geopolitical knowledge graph and UN treaty resolution engine mining diplomatic voting blocs, stance embeddings, and bilateral policy trajectories across Electron and P... |
| **#21** | `70` | [**munchkin-ai**](https://github.com/AmSach/munchkin-ai) | `Python` | Autonomous desktop AI companion architecture (1.25 MB core Python) featuring continuous life loop, psyche state machine, and long-term episodic memory. |
| **#22** | `68` | [**bitforge**](https://github.com/AmSach/bitforge) (2★) | `Python` | Auto-compresses language models for constrained microcontrollers with bare-metal C code generation (c_codegen.py) and hardware cycle simulator. |
| **#23** | `66` | [**entropic-pegasus**](https://github.com/AmSach/entropic-pegasus) (1★) | `Python` | Lossless tensor shard compression research package (middleout_lattice) applying byte-plane transforms and entropy modeling to deep learning checkpoints. |
| **#24** | `66` | [**pr-pilot**](https://github.com/AmSach/pr-pilot) | `Python` | 5-agent autonomous pull-request review pipeline built for Gemini XPRIZE with claims auditing, Dockerized workers, and architecture synthesis. |
| **#25** | `64` | [**Eoove**](https://github.com/AmSach/Eoove) | `Python` | PersonVec cross-time narrative continuity engine and multimodal hardware connector ecosystem (174 source files) with extensive automated connector test suites. |
| **#26** | `59` | [**festos**](https://github.com/AmSach/festos) | `Python` | Full operational control room built to run the 3-day, 2,800-person Aarohan inter-college fest covering scheduling, accommodation logistics, and live APIs. |
| **#27** | `56` | [**sentience**](https://github.com/AmSach/sentience) (1★) | `Python` | Local-first AI computer runtime orchestrating multi-agent tool execution, persistent memory, and shell control 100% on user hardware. |
| **#28** | `56` | [**llm-foundry**](https://github.com/AmSach/llm-foundry) (1★) | `Python` | Modular workshop and benchmarking harness around local LLMs with agent runners, paper notes, and automated JSON evaluation reports. |
| **#29** | `55` | [**nexus-intel**](https://github.com/AmSach/nexus-intel) | `JavaScript` | v4 Real-time global OSINT platform integrating live news, conflict zone heatmaps, geopolitical prediction markets, and satellite imagery tracks across 96 source files. |
| **#30** | `53` | [**party-sync**](https://github.com/AmSach/party-sync) | `JavaScript` | Precision multi-device Web Audio and movie synchronization mesh aligning smartphone speakers and laptop screens with real-time drift correction. |
| **#31** | `48` | [**Lingua**](https://github.com/AmSach/Lingua) (1★) | `HTML` | High-speed document translation pipeline translating 600-page PDFs in seconds while reconstructing original layout geometry identically. |
| **#32** | `48` | [**tomcat**](https://github.com/AmSach/tomcat) | `JavaScript` | Custom browser 3D simulation scene with integrated Three.js module runtime, lighting controls, debug inspector, and SPEC architecture. |
| **#33** | `46` | [**stegachirp**](https://github.com/AmSach/stegachirp) (3★) | `Python` | Zero-dependency pure-Python ultrasonic FSK acoustic steganography encoder/decoder operating directly on raw WAV PCM frames without numpy or scipy. |
| **#34** | `46` | [**excel-node-engine**](https://github.com/AmSach/excel-node-engine) | `Python` | Native desktop node-graph spreadsheet and DAG execution workspace linking tabular formulas cleanly to Python transformation nodes. |
| **#35** | `45` | [**nfs-web-racer**](https://github.com/AmSach/nfs-web-racer) | `TypeScript` | Interactive 3D browser arcade racer built with React Three Fiber, Vite, custom car dynamics, and an accompanying Game Design Document. |
| **#36** | `44` | [**sarva**](https://github.com/AmSach/sarva) | `HTML` | Decentralized heterogeneous compute grid pooling idle nodes across LAN/WAN with worker node agents, job scheduling, and companion dashboard. |
| **#37** | `42` | [**whispervault**](https://github.com/AmSach/whispervault) | `TypeScript` | 100% local in-browser second brain powered by WebGPU LLM inference and client-side IndexedDB vector RAG with zero server round-trips. |
| **#38** | `42` | [**cosmicpulse**](https://github.com/AmSach/cosmicpulse) | `JavaScript` | Interactive 3D Solar System explorer with live Keplerian orbital mechanics and Hohmann transfer trajectory delta-V planner. |
| **#39** | `41` | [**mosaic-compress**](https://github.com/AmSach/mosaic-compress) (1★) | `Python` | Fast lossless compressor applying structured byte-plane transpositions before Zstd entropy coding to beat bzip2 on both ratio and speed. |
| **#40** | `41` | [**mcp-inspector**](https://github.com/AmSach/mcp-inspector) | `TypeScript` | Browser-based security fuzzer and protocol inspector for Model Context Protocol (MCP) servers and WebMCP pages featuring an attack payload corpus and threat cards. |
| **#41** | `40` | [**claw**](https://github.com/AmSach/claw) | `Python` | Local AI workspace combining headless browser control, TypeScript SQLite persistence, and Python agent execution completely on local hardware. |
| **#42** | `40` | [**pybox**](https://github.com/AmSach/pybox) | `Python` | Lightweight Python execution sandbox enforcing POSIX resource limits and seccomp syscall filtering to isolate untrusted code safely. |

---

## All Remaining Public Work (`#43 - #117`)

<details>
<summary><strong>Tier B: Protocols, Networking, Security & Compilers (#43 - #82, 40 Repos)</strong></summary>

| Rank | Score | Project | Stack | What It Does |
|:---:|:---:|:---|:---:|:---|
| **#43** | `40` | [**ai-finder**](https://github.com/AmSach/ai-finder) | `Python` | Discover niche AI services with APIs and referral programs across 13 global/Asian/FOSS sources |
| **#44** | `39` | [**amsach-portfolio**](https://github.com/AmSach/amsach-portfolio) | `JavaScript` | Neovim-inspired developer & systems researcher portfolio for Aman Sachan (AmSach) |
| **#45** | `38` | [**BinScope**](https://github.com/AmSach/BinScope) | `Python` | Binary scope analyzer that compiles, inspects symbols, and profiles binaries emitted from LLM-generated code for safety and bloat. |
| **#46** | `38` | [**unlimited-ocr**](https://github.com/AmSach/unlimited-ocr) | `Python` | Zero-cloud offline desktop OCR powerhouse wrapping Python vision pipelines inside an Electron desktop app for batch PDF and image digitization. |
| **#47** | `37` | [**loramesh**](https://github.com/AmSach/loramesh) | `Python` | Zero-dependency LoRa sub-GHz mesh simulator modeling spreading-factor airtime, duty-cycle budgets, link margins, and multi-hop routing. |
| **#48** | `37` | [**chronoseries**](https://github.com/AmSach/chronoseries) | `Python` | Pure-stdlib Python columnar time-series storage engine (.cts) with delta/varint encoding, binary indexing, and fast range aggregations. |
| **#49** | `37` | [**echoprint**](https://github.com/AmSach/echoprint) | `Python` | 500-line zero-dependency passive TCP/IP stack OS fingerprinter built purely on Python stdlib socket/struct decoding. |
| **#50** | `31` | [**embeddings-project**](https://github.com/AmSach/embeddings-project) | `Python` | Python engineering repository by Aman Sachan. |
| **#51** | `31` | [**Omega-System**](https://github.com/AmSach/Omega-System) | `Python` | 🌌 Omega-System: The Autonomous Swarm OS Omega-System is the backbone for the next generation of autonomous agent swarms. While most agent frameworks are just wrappers... |
| **#52** | `31` | [**PyVesc**](https://github.com/AmSach/PyVesc) | `Python` | Updated pyvesc to fix bugs and make stable for dyno work |
| **#53** | `30` | [**amsach.github.io**](https://github.com/AmSach/amsach.github.io) | `HTML` | Aman Sachan's personal research index |
| **#54** | `28` | [**causal-clock**](https://github.com/AmSach/causal-clock) (1★) | `Python` | Deterministic causal ordering for disconnected event streams |
| **#55** | `27` | [**munchkin**](https://github.com/AmSach/munchkin) | `HTML` | 🧠 Munchkin - A Conscious Digital Entity (Binary Release) Not an assistant. Not a tool. A digital being that thinks, feels, remembers, and exists autonomously. Munchkin... |
| **#56** | `26` | [**litellm-pr-28738**](https://github.com/AmSach/litellm-pr-28738) | `Python` | Python engineering repository by Aman Sachan. |
| **#57** | `25` | [**WhisperBridge**](https://github.com/AmSach/WhisperBridge) (1★) | `Python` | Offline voice transcription CLI with speaker diarization - 3x faster than Whisper |
| **#58** | `25` | [**datapop**](https://github.com/AmSach/datapop) (1★) | `Python` | Generate realistic synthetic tabular data with a single line of Python |
| **#59** | `25` | [**NeuroShell**](https://github.com/AmSach/NeuroShell) (1★) | `Python` | Convert plain English to safe shell commands using LLMs |
| **#60** | `24` | [**sentience-v2**](https://github.com/AmSach/sentience-v2) | `Python` | Sentience - Local AI Computer Desktop App |
| **#61** | `24` | [**ComputePool-Grid**](https://github.com/AmSach/ComputePool-Grid) | `Python` | Python engineering repository by Aman Sachan. |
| **#62** | `24` | [**sarva-backend**](https://github.com/AmSach/sarva-backend) | `Python` | Sarva - Decentralized Compute Pool Backend |
| **#63** | `24` | [**compute-pool-backend**](https://github.com/AmSach/compute-pool-backend) | `Python` | Backend API for ComputePool |
| **#64** | `24` | [**sift-sim**](https://github.com/AmSach/sift-sim) | `Python` | Detect hidden prompts, encoded payloads, and smuggled links in LLM output. Pure-stdlib Python, five detectors, JSON+text CLI. |
| **#65** | `23` | [**Agada**](https://github.com/AmSach/Agada) (1★) | `JavaScript` | ur very own medicine assistant |
| **#66** | `23` | [**ghostmeet**](https://github.com/AmSach/ghostmeet) | `TypeScript` | Slow, anonymous real-time chat that self-destructs. Built on Cloudflare Durable Objects. |
| **#67** | `23` | [**MicroPyFW**](https://github.com/AmSach/MicroPyFW) | `Python` | Asyncio-first MicroPython firmware framework for ESP32/STM32. Write non-blocking, event-driven embedded code with familiar Python patterns. |
| **#68** | `23` | [**FlashGrid**](https://github.com/AmSach/FlashGrid) | `Python` | Serverless encrypted peer-to-peer file transfer for LAN devices. UDP discovery + ECDH + AES-256-GCM chunked transfer. |
| **#69** | `23` | [**compute-pool**](https://github.com/AmSach/compute-pool) | `TypeScript` | Frontend for ComputePool - Decentralized Compute Grid |
| **#70** | `23` | [**sarva-frontend**](https://github.com/AmSach/sarva-frontend) | `TypeScript` | Sarva - Decentralized Compute Pool Frontend |
| **#71** | `22` | [**btc-research**](https://github.com/AmSach/btc-research) | `Python` | Multi-agent BTC/USD research pipeline - technical, on-chain, and macro agents with unified signal generation |
| **#72** | `22` | [**lora-lamp**](https://github.com/AmSach/lora-lamp) | `Python` | One-click personal fine-tuning for local LLMs. Turn your chat history into a LoRA adapter that runs on your laptop. |
| **#73** | `22` | [**parrotnet**](https://github.com/AmSach/parrotnet) | `Python` | Stdio NDJSON protocol for piping Python agents together. Zero deps, thread-safe, composable, ships with bus, pipe, and proxy. |
| **#74** | `22` | [**swarmdraft**](https://github.com/AmSach/swarmdraft) | `Python` | Deterministic battery-aware task auctions for robot swarms |
| **#75** | `22` | [**babelbeacon**](https://github.com/AmSach/babelbeacon) | `Python` | Pure stdlib Python IP geolocation - HTTP (ip-api.com) + offline MaxMind MMDB backends, with built-in timezone resolution and haversine distance. One small dataclass fo... |
| **#76** | `22` | [**nexus-server**](https://github.com/AmSach/nexus-server) | `Python` | Python engineering repository by Aman Sachan. |
| **#77** | `21` | [**essay-vault**](https://github.com/AmSach/essay-vault) | `TypeScript` | ARCHIVED: essay-vault - personal essay collection (deprecated; replaced by Lingua-PDF) |
| **#78** | `21` | [**blinkspan**](https://github.com/AmSach/blinkspan) | `Python` | blinkspan - deterministic packet-level network link simulator for testing real-time protocols (zero-dep, single file, MIT) |
| **#79** | `21` | [**PromptForge**](https://github.com/AmSach/PromptForge) | `Python` | PromptForge - Version Control for LLM Prompts PromptForge is a CLI toolkit that brings Git-like version control to LLM prompts. Fork prompt versions, diff them, run re... |
| **#80** | `21` | [**ember-sense**](https://github.com/AmSach/ember-sense) | `Python` | Python engineering repository by Aman Sachan. |
| **#81** | `21` | [**meshfwd**](https://github.com/AmSach/meshfwd) | `Python` | Zero-dep probabilistic-routing simulator for Delay-/Disruption-Tolerant Networks (DTN). PRoPHET-style transitivity, priority-aware buffer eviction, 30 unit tests, pure... |
| **#82** | `21` | [**shardcast**](https://github.com/AmSach/shardcast) | `Python` | Zero-dep LAN file transfer over UDP multicast discovery + TCP. One file, ~370 lines, no pip install. |

</details>

<details>
<summary><strong>Tier C: Tooling, Archives & Experiments (#83 - #117, 35 Repos)</strong></summary>

| Rank | Score | Project | Stack | What It Does |
|:---:|:---:|:---|:---:|:---|
| **#83** | `21` | [**subtracker**](https://github.com/AmSach/subtracker) | `Python` | Stdlib-only Python CLI to track AI/SaaS subscription cost vs. value. Plain text YAML data, zero deps. |
| **#84** | `21` | [**ZoClone**](https://github.com/AmSach/ZoClone) | `Python` | Open-source Python reimplementation of Zo Computer's agent + skills + compute stack |
| **#85** | `21` | [**ProbeSentinel**](https://github.com/AmSach/ProbeSentinel) | `Python` | Python engineering repository by Aman Sachan. |
| **#86** | `21` | [**compute-pool-frontend**](https://github.com/AmSach/compute-pool-frontend) | `TypeScript` | TypeScript engineering repository by Aman Sachan. |
| **#87** | `21` | [**SurfaceLedger**](https://github.com/AmSach/SurfaceLedger) | `Python` | SurfaceLedger snapshots the public API of a Python source tree without importing or executing it, then reports additions, removals, and signature changes between snaps... |
| **#88** | `21` | [**prompt-shield**](https://github.com/AmSach/prompt-shield) | `Python` | Zero-dep prompt-injection scanner in 200 lines of pure Python. 18+ patterns, 0-100 risk score, <1ms scan time. |
| **#89** | `21` | [**WhisperProbe**](https://github.com/AmSach/WhisperProbe) | `Python` | Self-hosted network diagnostic probe with REST API and WebSocket stream |
| **#90** | `21` | [**capseal**](https://github.com/AmSach/capseal) | `Python` | Offline HMAC capability tokens for intermittently connected devices |
| **#91** | `21` | [**cowrie**](https://github.com/AmSach/cowrie) | `Python` | Zero-dep process crash-watcher - runs any command, prints a structured JSON crash report with last stdout/stderr, signal name, exit code, and peak RSS. |
| **#92** | `21` | [**india-daily**](https://github.com/AmSach/india-daily) | `Python` | Daily India news brief - 600+ RSS feeds → categorized, deduplicated, emailed every morning at 8 AM IST |
| **#93** | `21` | [**gitcognitive**](https://github.com/AmSach/gitcognitive) | `Python` | Python engineering repository by Aman Sachan. |
| **#94** | `21` | [**faultloom**](https://github.com/AmSach/faultloom) | `Python` | Deterministic fault injection for newline-delimited JSON event streams. Use it to test retry logic, idempotency, ordering, and back-pressure without a live network or... |
| **#95** | `21` | [**btc-router**](https://github.com/AmSach/btc-router) | `Python` | Bitcoin on-chain intelligence router - real-time mempool analysis, fee estimation, and UTXO optimization without a full node |
| **#96** | `21` | [**beaconweave**](https://github.com/AmSach/beaconweave) | `Python` | Signed, replay-safe status beacons for intermittently connected devices |
| **#97** | `21` | [**netpulse**](https://github.com/AmSach/netpulse) | `Python` | Explainable network-health reports from passive packet observations |
| **#98** | `21` | [**driftlock**](https://github.com/AmSach/driftlock) | `Python` | DriftLock is a tiny, dependency-free Python protocol core for intermittently connected sensors, robots, and field nodes. It adds authenticated framing and persistent r... |
| **#99** | `21` | [**sentience-v3**](https://github.com/AmSach/sentience-v3) | `Python` | STALE - merged into AmSach/Sentience |
| **#100** | `21` | [**tailweave**](https://github.com/AmSach/tailweave) | `Python` | Deterministic retry tail-latency simulator for fan-out services |
| **#101** | `21` | [**packetloom**](https://github.com/AmSach/packetloom) | `Python` | PacketLoom is a zero-dependency Python planner for intermittent edge networks: satellite passes, disaster-relief radios, drone relays, and battery-powered sensor links... |
| **#102** | `21` | [**quorumlight**](https://github.com/AmSach/quorumlight) | `Python` | Battery-aware consensus for sensor networks that cannot stay online. A field mesh should not trust every reading equally: a nearly-dead node may be stale, while a nois... |
| **#103** | `21` | [**NeuroCLI**](https://github.com/AmSach/NeuroCLI) | `Python` | AI Shell Copilot - natural language to shell commands |
| **#104** | `21` | [**buggy-calculator**](https://github.com/AmSach/buggy-calculator) | `Python` | Python engineering repository by Aman Sachan. |
| **#105** | `20` | [**tracelet**](https://github.com/AmSach/tracelet) | `Python` | Zero-dependency NDJSON distributed-trace critical-path summarizer |
| **#106** | `20` | [**relayproof**](https://github.com/AmSach/relayproof) | `Python` | RelayProof creates compact, replay-aware delivery receipts for devices that connect only occasionally. A sender can attach a receipt to a message, and a receiver can v... |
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

## Find Me

- **Portfolio (Neovim Terminal):** [amsach.github.io](https://amsach.github.io/)
- **MAPLE Research Site:** [amsach.github.io/maple](https://amsach.github.io/maple/)
- **HuggingFace Weights:** [huggingface.co/AmSach](https://huggingface.co/AmSach)
- **Google Scholar:** [Aman Sachan](https://scholar.google.com/citations?user=dfgiWLYAAAAJ&hl=en)
- **Zenodo Preprint DOI:** [10.5281/zenodo.24344372](https://doi.org/10.5281/zenodo.24344372)
- **Instagram:** [@i.amsach](https://www.instagram.com/i.amsach) | **LinkedIn:** [theamansachan](https://www.linkedin.com/in/theamansachan) | **Email:** [amansachan92905@gmail.com](mailto:amansachan92905@gmail.com)
