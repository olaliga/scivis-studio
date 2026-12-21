# Decisions
- Public GitHub by owner instruction. No Pages deployment.
- MIT Anatomy 1482e8469b0a9e0d8cc18ea2740a01423d29ae80 fetched at setup. See ANATOMY-LICENSE. Original slabOf, projection, recorded slabs, settle and auditOrExit. Static pose only, one-unit depth sampling. Arrow and particle symbols are separate SVG annotations. White technical slide with labels per brief.
- Keep a small scene format pending adapter work. Chromium renders PNG. PptxGenJS (MIT) draws annotations over the rendered solids. Native 3D face conversion remains open.
- Plasma v2 separates a reusable transparent asset from the annotated white figure. Materials use Anatomy geometry with custom SVG shading. Fixed screen-space leaders require visual review. Keep v1 as the slide benchmark.
- Use one branch and PR per phase to simplify mobile review. Separate commits preserve individual revisions. Keep feat/bootstrap as the MVP branch after PR #2 lands there.

## Toolkit kickoff

- SCV-001 · Maintain the backlog in Git next to the PRD. One source of task status works without additional GitHub Project permissions. Workstreams are responsibilities, not persistent services or separate branches.
- SCV-002/003 · Keep both existing scene formats until adapters can round-trip representative cases. A planning draft deliberately has no invented geometry, empty renderer or passing checks.
- SCV-014/019 · Study the paper and public sources independently. Keep image generation optional, numeric content deterministic and third-party rights subject to review. See docs/research/PAPERBANANA.md.
- SCV-020 · Keep SVG as default. The shadow-only feasibility probe preserved non-shadow nodes but increased size about fourfold. See docs/research/PILOT.md.
- SCV-010 · Build the offline gallery from existing repository assets. No hosted site or server. Avoid committing duplicate binary payloads. Reference links need a network connection.

## SCV-010 手機檢視

工作區檔案連結在手機上取用失敗，iOS 檔案預覽也未必能執行離線 HTML。保留單檔下載，新增 GitHub 靜態圖庫和可選的本機 HTTP 預覽。預覽只提供明列的範例，ZIP 包含直接可看的 PNG。服務預設綁定 loopback，無帳號驗證，不對外部署。個人 Cloud 預覽網址與草稿不進 Git。新題目交由能讀取專案的 Agent 執行，圖庫不送出任務。

## SCV-001 / 022 產品與研究分開追蹤

產品版本看使用者能完成的任務，研究看同題證據，狀態以 BACKLOG.md 為準。C 組先依既定協議測生成與審圖，再另計可選的程式重建。D 組只在非定量圖層保留生成素材。既有試作不計為完整比較。

## SCV-007 / 013 安裝與單圖重建

- 分開瀏覽、Python 標準庫工具與完整繪圖環境。requirements.txt 只記錄標準庫需求，npm 依鎖檔安裝，Anatomy 另鎖 Git commit。研究工具不加入必要相依套件。
- 維持四個公開範例目錄、既有直接執行入口與 cache.mjs 匯入相容性，避免搬動圖稿使外部連結失效。兩個主題的投影片標註各自維護，瀏覽器與安裝設定集中於 scripts/。
- 新的 npm run render 預設在 drafts/ 中建立一次性副本。原本的 bash test.sh 繼續重建現有檔案並做完整驗證。日常試用不必改動 Git 追蹤的圖稿。
- 上游範例檢查改用系統分配的本機連接埠，且必須讀到非零線端數。自訂 SVG 可能沒有上游線端標記，仍需另行檢查。

## SCV-004 / 024 共用 Skill

維護 .agents/skills/scivis-studio 一份來源。Claude Code 用相對目錄連結並透過 CLAUDE.md 匯入 AGENTS.md。OpenCode 已辨識 .agents/skills，無須再建立第三份設定。CLI 探索用選配的隔離測試，正常套件安裝不需要額外客戶端。探索成功與模型主動選用、出圖、驗收分開報告。

## Sprint 1 · 場景與研究並行

- SCV-003 先用唯讀投影核對 ID、關係與單位。原生資料保留相機、色盤和未映射的物件。直接修改投影會被拒絕，避免無聲丟失變更。預設重建仍讀原生場景。
- SCV-019、020、021、022 的可行性和素材紀錄與產品操作同列 P0。正式模型供應商整合留在 P1。這次分工共用 feat/bootstrap 和 PR #1，執行工具不增加付費服務依賴。
- [單題試驗](docs/research/ETCHING_01.md)顯示 A、D 都能隔離改色，D 的檔案約放大 81 倍。繼續以向量版交付。B、C 保留作構圖研究。能否改善閱讀須等獨立驗收。生成素材在確認散布權之前不加入公開版本。

## Sprint 2 · 指定場景與數值輪廓

- SCV-007 逐一支援已知原生格式，檢查副本後在暫存區重建，最後才建立全新輸出目錄。變動清單分成場景 ID 和 SVG ID，避免漏報共用色影響的圖例。固定標註仍要人工核對。
- SCV-033 至 035 把 ViennaPS 的可行性研究提前。只執行比對版本與指紋的官方 2D Python 範例。上游 GPL-3.0 的工具與轉檔依賴另行安裝，預設流程不下載。未提供物理單位時只保留模型座標，不宣稱是 nm 或秒。
- SCV-043 將規劃清單與直接出圖分開。B 發生時序錯誤，C 本輪三項關係均可辨，兩者輸出仍無獨立物件。D 帶來明顯容量成本。保留 A 作為可編輯的預設交付。詳見[下一輪工作](docs/engineering/SPRINT_2.md)。
