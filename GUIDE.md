# SciVis Studio 操作手冊

[回首頁](README.md) · [電漿蝕刻圖解](plasma-v2/figure.png) · [無標註素材](plasma-v2/art.png)

<a id="new-figure"></a>
## 我要畫一個新題目

**直接在有這份 repo 的 Codex 對話中說明需求。** 可以跳過圖庫和下載。圖庫用於挑選參考圖或取得既有成品，按「複製需求」只會把文字放到剪貼簿。

1. 在 Codex 選擇能讀取 `olaliga/scivis-studio` 的工作區，使用 `feat/bootstrap` 分支或其副本。先確認工作區有 [.agents/skills/scivis-studio/SKILL.md](.agents/skills/scivis-studio/SKILL.md)。可用手機交代，電腦上的指令交給 Agent 執行。
2. 貼上下面這段話。換掉主題、讀者和他需要看懂的重點即可。

> 請依照 .agents/skills/scivis-studio/SKILL.md，給剛學 ResNet 的工程師畫一張繁中圖。用兩個 2 × 2 的矩陣說明殘差連接，讓讀者能指出哪一路保留原輸入，並算出相加後的左上角。請查證原論文，畫到我能在手機看到 PNG，並交付可編輯 SVG、原始場景、繪圖程式和驗證結果。先留在工作區，不公開、不付費。

3. 打開回傳的預覽圖。對照右邊捷徑和原始輸入，再手算左上角。如果只拿到 `brief.md` 等四份規劃檔，代表只完成建檔。**新題目需要 Agent 依內容補寫場景、繪圖程式和測試**。這一步尚無通用的一鍵產圖指令。
4. 在同一個對話接著說「只將捷徑箭頭改成紫色，保留文字、矩陣和其他箭頭。給我前後對照並檢查差異。」確認這個改動符合你的需求。
5. 需要帶走時，請 Agent 打包整份圖稿專案。PNG 適合看圖，SVG 適合手動修改，原始場景和程式留給下次重建。`drafts/` 預設不進 Git，換工作區前請保存 ZIP，或指定有權寫入的位置另存版本。

[想查實際建檔指令](#在手機交代一個新題目) · [只想修改現有圖稿](#用-codex-改圖)

## 用 iPhone 試看

1. 用 Safari 打開[手機圖庫](gallery/README.md)，直接往下滑看五張圖。點選第一張電漿蝕刻圖解。放大看右上角的 Si–Cl 表面反應，再沿著藍色箭頭找溝槽底部的離子落點。
2. 開啟無標註素材。應該只剩剖面、粒子與箭頭。長按圖片儲存，放到深色投影片上，四周應露出投影片底色。若 GitHub 頁面沒有儲存選項，請先點檔案選單的 **Download raw file** 取得原檔。
3. 想測試不同受眾的版本，對照 [KV Cache 工程版](kv/figure.png) 和 [主管版](executive/figure.png)。兩張都保留三組舊資料並新增一組橙色資料。工程版另列出 K、V 各自的張量形狀。

![電漿蝕刻剖面與表面反應放大圖](plasma-v2/figure.png)

## 試按「隱藏標註」

[下載 v2 互動預覽](plasma-v2/preview.html)。GitHub 可能顯示 HTML 原始碼，請選 **Download raw file**，保留副檔名 `.html`，在電腦以 Chrome 或 Firefox 開啟下載的檔案。這個檔案可離線使用。

- 點圖下方的 **隱藏標註**，文字、引線與右上放大圖應消失，剖面與粒子保留。
- 再點 **顯示標註**，圖解應完整復原。切換只改變畫面，不會修改原檔。
- iPhone「檔案」預覽可能不執行 JavaScript。若看不到按鈕，先用上方兩張 PNG 對照。實機 Safari 尚未驗證。

## 用 Codex 改圖

在 Codex 開啟包含本專案的工作區，確認可讀取 feat/bootstrap 分支，再貼上以下需求。只要查看結果，不需要原始儲存庫的寫入權限。

> 請以 olaliga/scivis-studio 的 feat/bootstrap 為基準，在暫存副本把 plasma-v2/scene.json 的 palette.mask 改成 ["#e5dcff","#a690ea","#574297"]。只改遮罩配色，保留粒子、文字和構圖。重建 v2 並驗證，給我修改前後的 PNG 和新版 SVG。先不要推送到 GitHub。

確認只有兩側遮罩變紫後，下載修改後的檔案。若想保存可重建的版本，請一併保存修改後的 scene.json 到自己的工作區。請勿在公開儲存庫提交公司機密、未公開配方或金鑰。

## 下載與手動編輯

點選下表檔案後，使用 **Download raw file** 下載。先另存副本，手動修改輸出檔不會回寫到場景，重新產圖會覆寫同名檔案。

| 用途 | 圖片 | 可編輯檔 |
|---|---|---|
| 電漿蝕刻 v2，含表面放大圖 | [白底 PNG](plasma-v2/figure.png) | [分層 SVG](plasma-v2/figure.svg) |
| 電漿蝕刻 v2，放進自己的版面 | [透明 PNG](plasma-v2/art.png) | [透明 SVG](plasma-v2/art.svg) |
| 電漿蝕刻 v1，16:9 投影片 | [PNG](plasma/figure.png) | [PPTX](plasma/figure.pptx) · [SVG](plasma/figure.svg) |
| KV Cache 工程版 | [PNG](kv/figure.png) | [PPTX](kv/figure.pptx) · [SVG](kv/figure.svg) |
| KV Cache 主管版 | [PNG](executive/figure.png) | [PPTX](executive/figure.pptx) · [SVG](executive/figure.svg) |

**測試 PowerPoint**　開啟 v1 的 PPTX，點選標題改字，再選一支藍色箭頭改色。兩者應可分開修改，立體剖面是一張合成圖。v2 尚無 PPTX，可將透明 PNG 插入投影片。

**測試 Inkscape**　開啟 v2 的分層 SVG，在「圖層與物件」隱藏 Labels，右上放大圖應仍在。再隱藏 Detail，放大圖才會消失。使用文字工具修改 Mask，另存後重新開啟確認。PNG 只適合看圖和貼入文件。

## 電腦安裝與測試

只想看圖或下載檔案可以略過本節。以下使用 Linux、Bash、Git、Node.js 24、npm、Python 3.12（指令為 python）與 /usr/bin/chromium。第一次需要連線 GitHub 和 npm，並讓本機連接埠 39761 保持可用。

### 第一次安裝

在終端機執行以下指令。已有專案副本時，先保存自己的修改，再進入專案目錄並確認分支，略過 clone。

```bash
git clone --branch feat/bootstrap https://github.com/olaliga/scivis-studio.git
cd scivis-studio
git status -sb
bash setup.sh
```

安裝腳本取得固定版本的 [Anatomy](https://github.com/wheresryan22/anatomy)，安裝鎖定的 npm 相依套件，建置官方 Dial Indicator 範例。成功時應見到 `line ends: 0 of 367` 和 `console: clean`。若是 0 of 0，請檢查本機測試頁是否載入。

### 只改一張圖

在專案根目錄用文字編輯器打開 [plasma-v2/scene.json](plasma-v2/scene.json)，將 palette.mask 的值改成 `["#e5dcff","#a690ea","#574297"]`，儲存後執行以下指令。

```bash
set -o pipefail
node plasma-v2/render.mjs | tee plasma-v2/check.log && python plasma-v2/verify.py
```

開啟 `plasma-v2/figure.png` 確認配色，或用瀏覽器開啟 `plasma-v2/preview.html`。調整幾何或視角後，需要人工檢查引線和落點。v1 的色碼格式不同，請參考 [v1 場景](plasma/scene.json)。

### 重建全部

```bash
bash test.sh && echo "全部自動測試通過"
```

這會重建四組輸出並更新各目錄的 check.log 和 validation.json。看到最後的「全部自動測試通過」才代表指令成功。若失敗，請把終端機的第一段錯誤、執行指令和所在分支交給 Codex，先移除敏感資訊。

- 找不到 chromium 時，執行 `command -v chromium` 確認路徑符合上方需求。
- 找不到 anatomy 或 npm 模組時，確認正在專案根目錄，且 `bash setup.sh` 已成功完成。
- 自動測試涵蓋靜態幾何、SVG 結構、PNG 尺寸、部分 PPTX 結構和 Chromium 手機寬度。科學內容、標註位置及實際軟體編輯仍需人工確認。

[蝕刻原理與來源](plasma/knowledge.md) · [KV Cache 假設](kv/knowledge.md) · [v2 驗證報告](plasma-v2/validation.json) · [開發進度](PROGRESS.md) · [路線圖](ROADMAP.md)

## 探索開發中的工具

以下指令在 feat/bootstrap 專案根目錄執行，只用 Python 3.12 標準庫即可建立草稿或組裝圖庫。兩者不會呼叫模型、推送 Git 或部署網站。輸出放在 Git 忽略的 drafts/，請另行備份需要保留的內容。

### 在手機交代一個新題目

將這段話交給已取得專案的程式助理。可自由替換主題、受眾與要說明的重點。

> 請讀取 .agents/skills/scivis-studio/SKILL.md。幫我為工程師畫一張說明殘差連接的圖。標示兩條路徑及可以相加的形狀條件。先建草稿並查證，再製作可編輯 SVG、PNG、原始場景和檢查紀錄。只在本機工作，不付費、不推送。

[Skill 初稿](.agents/skills/scivis-studio/SKILL.md) 提供本庫工作流程。不同客戶端是否能自動發現 Skill 仍待實測，直接指定檔案即可請 Agent 閱讀。不使用 Agent 時也能用下列指令啟動同一份規劃。

```bash
python scripts/new_figure.py residual-01 --brief "說明殘差連接的兩條路徑與相加條件" --audience engineering
```

開啟 `drafts/residual-01/brief.md`。目錄另有待查證的 knowledge.md、構圖計畫 plan.md 和所有檢查均為 Not Tested 的 validation.json。這一步不產生圖片。接著補足來源、物件與圖層，讓 Agent 或開發者建立該題的 scene.json 與 renderer，再依實際程式執行驗證。相同目錄會拒絕覆寫，重試請選新的名稱。

自由主題可選 engineering、executive 或 poster。重現研究題目時改用下列其中一個指令，固定工程受眾以便比較。

```bash
python scripts/new_figure.py run-01 --case etching
python scripts/new_figure.py run-02 --case kv-cache
python scripts/new_figure.py run-03 --case convolution
python scripts/new_figure.py run-04 --case adsorption
```

### 互動圖庫與 ZIP 下載

手機可以直接開啟 [GitHub 圖庫](gallery/README.md)。如果已有自己的 Cloud 預覽連結，登入同一帳號並在瀏覽器開啟該連結，點右上角「下載圖庫 ZIP」。在 iPhone「檔案」點 ZIP 解壓縮，進入各資料夾開啟 PNG。解壓縮的 HTML 適合在桌面瀏覽器開啟。

想在自己的電腦試用相同的下載功能，執行 `python gallery/serve.py` 後開啟 http://127.0.0.1:3000/ 。此網址只在執行指令的裝置上可用。按 Ctrl+C 關閉。服務預設只接受本機連線，沒有提供帳號驗證。啟動時載入範例，更新圖稿後請重啟。完成開發環境安裝後可另開終端機執行 `node gallery/test.mjs --preview` 測試。

### 離線圖庫

```bash
python gallery/build.py
```

在桌面瀏覽器開啟 `drafts/scivis-gallery.html`。可切換電漿蝕刻與 KV Cache 的五種圖稿，從同一份檔案下載 SVG、PNG 和可用的 PPTX。CNN 與表面吸附標示為草案，可複製需求但還沒有成品。瀏覽與下載內嵌檔案不需要網路，點開外部來源或 GitHub 紀錄需要連線。瀏覽器若不允許寫入剪貼簿，請手動複製所選文字。

原始的 [gallery/index.html](gallery/index.html) 是組裝用模板。更新圖稿後請再次執行 build.py。完成完整安裝後，`bash test.sh` 會重建既有圖稿、驗證草稿路徑與科學算例、重新組裝並測試圖庫。執行 `node research/hybrid.mjs` 可另測陰影圖層替換，詳見[首次試驗](docs/research/PILOT.md)。
