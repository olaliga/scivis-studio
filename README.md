# SciVis Studio

**讓工程師把技術說明變成能查證、能修改、能再次使用的科學插圖。** 在 Codex、Claude Code 或 OpenCode 說明要給誰看、要解釋什麼，Agent 便可依本庫流程查證、建立場景、撰寫繪圖程式並驗證。新題目仍需逐案製作。

**[三種 Agent 快速開始](docs/agents.md) · [安裝與環境需求](INSTALL.md) · [我有新題目](GUIDE.md#new-figure) · [看圖與下載](gallery/README.md) · [一頁 PDF](docs/product/overview.pdf)**

三個 CLI 已在 Linux 測得可辨識同一份 Skill。跨模型產圖與改圖效果仍待[同題驗證](benchmarks/agents.md)。兩個主題共五種圖稿可以直接使用，四種產圖方法仍在研究中。[30 秒介紹與三分鐘展示](docs/product/INTRO.md) · [產品路線圖](ROADMAP.md) · [研究計畫](RESEARCH_ROADMAP.md) · [蝕刻四法](docs/research/ETCHING_01.md) · [KV 四法](docs/research/KV_01.md)

<table>
<tr>
<td width="50%"><a href="plasma-v2/figure.png"><img src="plasma-v2/figure.png" alt="電漿蝕刻的矽剖面、離子軌跡與表面反應放大圖"></a></td>
<td width="50%"><a href="kv/figure.png"><img src="kv/figure.png" alt="KV Cache 在 Prefill 與 Decode 階段的張量變化"></a></td>
</tr>
<tr>
<td><strong>電漿蝕刻</strong><br>用材料剖面解釋離子轟擊與表面反應。</td>
<td><strong>LLM KV Cache</strong><br>用兩組張量說明生成下一個 token 時，模型如何重用先前的計算。</td>
</tr>
</table>

## 我需要安裝什麼？

| 我想做的事 | 需要的工具 | 第一步 |
|---|---|---|
| 直接拿圖、改投影片 | 瀏覽器，編輯時另選 Inkscape 或 PowerPoint | [挑選現有圖稿](#我想直接使用圖稿) |
| 用自己的題目請 AI 畫圖 | Codex、Claude Code 或 OpenCode 擇一 | [啟動指令與第一個提示](docs/agents.md) |
| 在電腦看互動圖庫、建立需求草稿 | Python 3.9 以上，僅用標準庫 | [Python 快速試用](INSTALL.md#python) |
| 修改場景、重新產生圖檔 | Bash、Git、Python、Node.js、npm、Chromium 或 Chrome | [完整安裝清單](INSTALL.md#tools) |

### 第一次在電腦上重建一張圖

建議用 Linux、Python 3.12、Node.js 24。先準備[系統工具](INSTALL.md#tools)，再從終端機執行以下指令。已有開發版副本時，直接在專案根目錄從第三行開始。

```bash
git clone --branch feat/bootstrap https://github.com/olaliga/scivis-studio.git
cd scivis-studio
bash scripts/doctor.sh
npm run setup
npm run render -- plasma-v2
```

看到 **Preview** 後，用瀏覽器開啟該行的 HTML 路徑。每次試跑都會在 `drafts/` 建立新資料夾，裡面有預覽、SVG、PNG 和驗證紀錄。原本的圖稿保持不變。接下來可以試[把遮罩改成紫色](GUIDE.md#只改一張圖)。

已有自己的 kv 或 plasma-v2 場景副本時，用 `npm run render -- --scene drafts/my.json --output drafts/result` 重建到新目錄。

基本流程沒有額外的 Python 套件。[requirements.txt](requirements.txt) 說明 Python 需求。安裝腳本依 [package-lock.json](package-lock.json) 安裝 Node.js 套件並下載指定版本的 [Anatomy](https://github.com/wheresryan22/anatomy)。遇到問題請看[安裝排錯](INSTALL.md#常見問題)。

**選用研究案例**　[用 ViennaPS 官方 2D 模擬建立可編輯的 Si／SiO₂ 截面](engines/viennaps/README.md)。只想使用基本繪圖功能可以略過。

## 我想直接使用圖稿

不需要安裝開發環境或使用 AI 帳號。點選下表的檔案，再從 GitHub 檔案頁選擇 **Download raw file** 取得原檔。

| 想完成的事 | 建議從這裡開始 |
|---|---|
| 把蝕刻剖面放進自己的簡報 | 將[透明 PNG](plasma-v2/art.png) 插入投影片，或用 Inkscape 開啟[無標註 SVG](plasma-v2/art.svg) |
| 在課堂上逐步講解表面反應 | 下載[互動圖解](plasma-v2/preview.html)，用桌面瀏覽器開啟後切換標註。也可編輯[分層 SVG](plasma-v2/figure.svg) |
| 在 PowerPoint 修改文字與箭頭 | 下載[電漿蝕刻投影片](plasma/figure.pptx)、[KV Cache 工程版](kv/figure.pptx)或[主管版](executive/figure.pptx) |

PowerPoint 裡的文字、箭頭與圓點可以分別編輯，立體結構則是一張合成圖片。若要改動個別材料或張量，請選 SVG 或從場景重新產圖。

## 要改程式，從哪裡看？

| 內容 | 位置 |
|---|---|
| 範例的場景、圖稿、檢查紀錄 | [plasma-v2](plasma-v2/)、[plasma](plasma/)、[kv](kv/)、[executive](executive/) |
| 安裝、瀏覽器設定與單圖重建 | [scripts/](scripts/) 及 [npm 指令](package.json) |
| 圖庫與下載 | [gallery/](gallery/) |
| 固定題目、測試和研究 | [benchmarks/](benchmarks/)、[tests/](tests/)、[research/](research/) |
| 產品、設計決策與開發進度 | [docs/](docs/)、[DECISIONS](DECISIONS.md)、[PROGRESS](PROGRESS.md) |

[工程結構與繪圖入口](docs/engineering/ARCHITECTURE.md) · [完整測試說明](GUIDE.md#重建全部) · [用 Codex 修改](GUIDE.md#用-codex-改圖)

## 科學依據與使用範圍

- 圖中幾何、粒子和張量尺寸用於解釋原理。引用前請閱讀[蝕刻機制與假設](plasma/knowledge.md)及 [KV Cache 模型設定](kv/knowledge.md)。
- 自動測試涵蓋幾何、檔案結構與瀏覽器顯示。實驗數據、特定製程條件及領域適用性需另行確認。
- [Anatomy 的 MIT 授權](ANATOMY-LICENSE)涵蓋上游工具。本專案尚未另訂程式碼與圖稿的授權條款。如需轉載、散布或商用，請先向維護者確認。

[操作手冊](GUIDE.md) · [開發進度](PROGRESS.md) · [產品願景](docs/product/PRODUCT_VISION.md) · [開發路線圖](ROADMAP.md) · [工作清單](BACKLOG.md) · [回報問題](https://github.com/olaliga/scivis-studio/issues)
