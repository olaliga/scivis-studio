# SciVis Studio 操作手冊

[回首頁](README.md) · [電漿蝕刻圖解](plasma-v2/figure.png) · [無標註素材](plasma-v2/art.png)

## 用 iPhone 試看

1. 用 Safari 開啟上方的電漿蝕刻圖解。放大看右上角的 Si–Cl 表面反應，再沿著藍色箭頭找溝槽底部的離子落點。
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
