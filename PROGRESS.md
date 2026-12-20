**最新進度見文末 [Sprint 1](docs/engineering/SPRINT_1.md)。** 以下依執行順序記錄，各節所列下一步為當時狀態。

# Bootstrap and benchmarks
- Passed · Git clone with Cloud network permission, original light dial build, upstream lines check (0 floating of 367 endpoints). See bootstrap.log. Sandbox Chrome failed SIGTRAP, file URLs blocked. A busy port produced an empty result. Only the final loopback HTTP 200 run counts.
- Passed · three conceptual renders, source review in plasma/knowledge.md and kv/knowledge.md, static geometry audit (5, 14, 14 solids), visual PNG review and Chromium 390px width check. Initial substrate support error corrected by anchoring z=0. Repositioned labels and paths after visual review.
- Passed · SVG XML and sibling isolation on text, arrow transform, dot fill and layer transform. Inspected zipped PowerPoint XML and PNG dimensions. See each check.log and validation.json.
- Passed · example KV row counts, IDs and shape constraints in cache.mjs. No inference benchmark.
- Limited · upstream lines tool targets kit line markup. Custom arrows require visual review. Geometry audit excludes symbolic overlays. No automatic guarantee against all label collisions.
- Not Tested · physical iPhone, Safari, Inkscape, PowerPoint UI and independent domain review. These are next.
- GitHub creation API blocked by 403. Owner supplied public repository. Baseline README pushed. Submit changes via feat/bootstrap and leave unmerged.

## Plasma v2
- Built independent white and transparent SVG/PNG assets plus offline HTML. Run bash test.sh after setup. Existing v1 regression suite passed in an isolated copy. V2 renderer and verify.py passed separately.
- Fixed occluded ion endpoints by widening the opening. An inset shifted out of bounds during caption edits. Restored it and added a boundary regression check. Reviewed final rendered images.
- Passed static Anatomy audit for five solids, SVG IDs/layers and dimensions, RGBA format, Chromium 390px toggle. Not tested on iPhone, Inkscape or by a process expert. No v2 slide export. Next review particle paths and scientific interpretation before using as a benchmark.

## Git workflow
- Recorded the phase workflow on the existing PR #2 branch. Both PRs were open at verification. Review #2 into feat/bootstrap first, then continue the MVP on #1 until the owner approves main.

## First use
- PR #2 landed in feat/bootstrap. Keep working on PR #1. README provides a phone-first trial and GUIDE.md covers downloads, interactive preview, editing, setup and testing.
- Clean archive setup.sh and test.sh passed. Reviewed images and tested the purple mask in a separate copy. Normalizing the three mask colours reproduced the original SVG exactly. No changes to the committed artwork. iPhone Safari and desktop editors still need manual review.

## Public introduction
- README now introduces the examples, download formats, reproduction steps and licensing scope. GUIDE.md supports visitors without upstream write access. All 51 local link and image references checked. bash test.sh passed in a temporary copy and rendered examples were reviewed.

## Scientific Illustration Agent Toolkit · 啟動紀錄

- **下一項 SCV-003**　以 plasma-v2 與 kv 為兩種場景格式建立唯讀 adapter。先保留原始資料，再檢查唯一 ID、物件關係與單位。平行可啟動 SCV-015、011、012。詳見 [Roadmap](ROADMAP.md) 與 [Backlog](BACKLOG.md)。
- SCV-001、002　已建立產品願景、PRD、工程盤點、五條工作線與版本控制的任務清單。現有 MVP 使用 feat/bootstrap 和 PR #1。
- SCV-004、005、010　建立本庫 Skill 初稿、隔離的圖稿規劃工具、離線圖庫。草稿工具能建立新題目，尚不自動繪製。圖庫包含兩個已有圖像的主題及兩份研究需求。
- SCV-008、022　既有兩個主題與另兩個紙上算例的[檢查範圍](benchmarks/README.md)已記錄。未將算例視為完整插圖。
- SCV-014、020　[研究上游與授權](docs/research/PAPERBANANA.md)，記錄[一張生成式草稿及陰影替換](docs/research/PILOT.md)。純點陣稿未通過獨立物件編輯要求，沒有發布該圖或部署網站。
- Passed　隔離副本沿用已安裝的固定 Anatomy 與 Node 相依套件執行 bash test.sh，舊四組輸出、七個 Python 測試、390/1280 px 圖庫、下載內容比對通過。已檢視圖稿及圖庫截圖。獨立執行 node research/hybrid.mjs，六個落點中心均位於可見底部。
- Not Tested　新使用者五分鐘指標、全新 Session 自動發現 Skill、兩題端到端生成、實機 iPhone、桌面編輯軟體和領域專家驗收。尚無完整 A/B/C/D 比較。

## SCV-010 / SCV-013 手機流程

- Failed　使用者回報先前工作區下載連結及手機檢視不可用，舊入口也沒有清楚區分圖庫和新題目。
- 新增[靜態圖庫](gallery/README.md)、[新題目教學](GUIDE.md#new-figure)與可選的本機 HTTP 下載。新圖的場景、繪圖程式及驗證由 Agent 依題目編寫。
- Passed　隔離副本 bash test.sh 通過，檢視四組圖稿和離線圖庫。啟動 python gallery/serve.py 後用 node gallery/test.mjs --preview 測試 Chromium 觸控，320、390、430 px 下五種檢視、13 份單檔下載與原檔比對通過。另解壓瀏覽器下載的 ZIP，五張 PNG 和離線 HTML 均與來源一致。
- Not Tested　實機 iPhone Safari、首次使用者計時、兩份獨立陌生案例及人工驗收。下一步 SCV-013 請首次使用者自行提出題目、找到入口、檢閱及修改一處。架構工作仍按 SCV-003 進行。

## SCV-001 / 022 專案介紹與研究規劃

- 已整理[產品版本](ROADMAP.md)、[研究方法](RESEARCH_ROADMAP.md)、[介紹講稿](docs/product/INTRO.md)與[一頁 PDF](docs/product/overview.pdf)。下一項底層工作 SCV-003，SCV-013 可先觀察首次使用。
- Passed　隔離副本重跑既有 bash test.sh，檢視圖稿。Chromium 禁止本機檔案網址，改用記憶體內嵌圖檔。縮短版面後通過 320、390、793 px 寬度檢查並確認 A4 單頁與圖文顯示。
- Not Tested　完整 A/B/C/D 控制比較、陌生讀者理解、領域審查及實機驗收。無研究結論升級為預設功能。

## SCV-007 / 013 安裝與重構

- [安裝說明](INSTALL.md)、[共用執行入口](docs/engineering/ARCHITECTURE.md)、[環境與輸入測試](tests/runtime.test.mjs)。四個既有範例可單獨重建，SCV-007 仍待 SCV-003 的任意場景與格式驗證。
- Passed　Debian 13 全新副本下載固定 Anatomy，npm ci 安裝，重跑 setup 也通過。Node.js 24.22.3、npm 11.19.1、Chromium 156、Python 3.12.14 與 3.13.5。含空格的自訂瀏覽器路徑可用。原始範例 0/367 懸空，刻意提供 0/0 的反例會被拒絕。以 Python -S 試建需求及離線圖庫，無需第三方 Python 套件。
- Passed　四組隔離試跑未改動原範例，逐一比對 figure.svg 一致。隔離副本跑 npm test 和 bash test.sh，7 個 Python、3 個 Node 測試、四組輸出和 390/1280 px 圖庫通過。檢視五張圖稿，所有 SVG 含 art.svg 與原稿一致。混合實驗及單頁 PDF 重建通過。沙箱第一次執行 Node 子程序出現 EPERM，允許子程序後驗證通過。
- Not Tested　最低版本組合、macOS、Windows/WSL2、新使用者計時、iPhone 和桌面編輯軟體。下一步 SCV-003，SCV-013 繼續觀察首次安裝與新題目交付。

## SCV-004 / 024 跨客戶端探索

- Passed　Linux 隔離 HOME 與暫存專案執行 `python3 scripts/check_agents.py --probe codex claude opencode`。Codex CLI 0.172.0-alpha.2、Claude Code 2.1.353、OpenCode 1.19.6 各回報一個 scivis-studio 入口。臨時安裝的客戶端未加入專案依賴。初次 Codex 探測因缺暫存 HOME 失敗，建立目錄後通過。暫存區 helper alias 警告不影響 skills/list。
- Passed　隔離副本 bash test.sh，9 個 Python、3 個 Node 測試及 390/1280 px 圖庫通過，已檢視五種圖稿。
- Not Tested　未送模型提示。自動選用、登入後的繪圖修改、桌面與行動客戶端、跨平台連結相容性仍待實測。下一項 SCV-024 依[共用試驗](benchmarks/agents.md)核對 KV Cache，底層工程仍為 SCV-003。

## Sprint 1 · 四包交付待審

- [工作單與下一輪](docs/engineering/SPRINT_1.md)　#3 SCV-003、008 兩種唯讀場景，#4 SCV-019、020、022 蝕刻四組試驗，#5 SCV-015、016、018 構圖與審圖，#6 SCV-021、022 試驗工具。沿用 feat/bootstrap 與 PR #1。
- Passed　隔離副本執行 `bash test.sh`。四組重建、26 個 Python 與 3 個 Node 測試、390 和 1280 px 圖庫通過，檢視五種輸出。另以 jsonschema Draft 2020-12 驗證兩份投影，無新增必要套件。補上標註的位置資訊後重跑 26 個 Python 測試及四份蝕刻 SVG 檢查通過。
- Passed　`node research/hybrid.mjs` 重現既有 D0。新 [A/D 試驗](docs/research/ETCHING_01.md) 分別測試無素材及使用生成光影的重建，四份輸出均有六個可見落點中心。A 與 D 都可只改兩條遮罩，光影可完整移除。私人報告的離線 HTML 在 Chromium 390 px 可載入七張圖片，逐頁檢視七頁 PDF。
- Failed　B 與 C 無獨立遮罩。B 有離子落點遮擋，C 的 Product 標籤移位後仍有引線交叉。紀錄保留在本機，公開庫僅收錄程式、說明及指紋。
- Not Tested　真人理解、獨立領域審查、iPhone Safari、桌面編輯器存檔重開、成本比較及從空白到驗收的完整計時。無方法排名。
- **下一項**　產品 SCV-007 指定場景副本重建，研究 SCV-022 KV Cache 四組複驗。SCV-013 可同步觀察新使用者第一次建立需求。

## Sprint 2 · 第一批交付

- Passed · SCV-007 在隔離副本執行 bash test.sh，34 個 Python、3 個 Node 測試、390/1280 px 圖庫與四組重建通過，四份主要 SVG 和原稿一致。另測自訂輸出目錄、只選 SVG 及 PNG、路徑含空格、重建副本、拒絕覆寫，檢視七份輸出。KV 改色影響兩格及三個標註。蝕刻改色影響兩條遮罩及三個 SVG 漸層。
- Passed · SCV-033、034、035 在獨立環境執行兩次官方 2D 範例。初始 111 條、最終 241 條線段，均保留一個最終內環。兩次初始指紋相同，最終稍有差異。使用現有 VTK 9.3.1，核對原始邊與 SVG 頂點，見[測試紀錄](engines/viennaps/evidence.json)。初次預覽找不到 CairoSVG，改用既有 Chromium，檢視 2640 × 1800 PNG。
- SCV-022、043 · [KV 四法](docs/research/KV_01.md)各一例。A、D 共用色改動 Passed。B 取樣順序 Failed，B、C 的獨立編輯 Failed。未對樣本排名。六頁本機 PDF 已逐頁檢視。原始樣本、上游原始碼與模擬檔留在本機。
- Not Tested · 陌生使用者、獨立領域審查、實機 iPhone、桌面應用程式另存重開、模擬的網格收斂與跨參數比較。沒有啟用新服務或合併分支。
- [交接](docs/engineering/SPRINT_2.md) · 下一項 SCV-027、006 單格與共用樣式，SCV-036 同步規劃參數對照。SCV-013 首次上手仍需真人觀察。
