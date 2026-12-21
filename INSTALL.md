# 安裝 SciVis Studio

[回首頁](README.md) · [看圖與下載](gallery/README.md) · [用自己的題目](GUIDE.md#new-figure) · [專案結構](docs/engineering/ARCHITECTURE.md)

先選一件你想完成的事。**本機腳本無須 API Key 或 pip install。另行使用模型時，登入與費用依供應商而定。**

| 目標 | 需要準備 | 成功時會看到 |
|---|---|---|
| 直接看圖、拿現成檔案 | 瀏覽器，開啟[手機圖庫](gallery/README.md) | 五張範例及原檔下載連結 |
| 自己組裝圖庫或建立新題目草稿 | 專案檔案、Python 3.9 以上 | [可離線開啟的圖庫或規劃文件](#python) |
| 依場景重建插圖、跑驗證 | [完整環境](#tools) | [自己產生的預覽、圖檔與檢查紀錄](#first-render) |

要用自然語言畫**全新題目**，請選用 [Codex、Claude Code 或 OpenCode](docs/agents.md)。建議用 Git clone 保留 Claude Code 的目錄連結。下方的重建指令只處理已實作的範例。

## 取得開發版

目前請選 `feat/bootstrap`。在終端機執行以下兩行，後續指令都在有 `package.json` 的專案根目錄執行。已有這份副本就略過下載。

```bash
git clone --branch feat/bootstrap https://github.com/olaliga/scivis-studio.git
cd scivis-studio
```

沒有 Git 也能先[下載分支 ZIP](https://github.com/olaliga/scivis-studio/archive/refs/heads/feat/bootstrap.zip)，解壓縮後進入該資料夾。只有完整安裝需要用 Git 取得原始 Anatomy。

<a id="python"></a>
## 只用 Python 試圖庫或草稿

安裝 [Python 3](https://www.python.org/downloads/) 後，確認版本並選一個指令試用。若系統只提供 `python`，確認它是 Python 3.9 以上再替換指令。Windows 也可以使用 `py -3`。

```bash
python3 --version
python3 gallery/build.py
```

桌面瀏覽器開啟終端機印出的 `drafts/scivis-gallery.html` 即可看圖與下載。想試含 ZIP 下載的版本，執行 `python3 gallery/serve.py`，開啟 http://127.0.0.1:3000/ ，用 Ctrl+C 關閉。

```bash
python3 scripts/new_figure.py my-first-figure --brief "解釋殘差連接的兩條路徑" --audience engineering
```

開啟 `drafts/my-first-figure/brief.md`。這一步只建立四份規劃與驗收文件，尚未出圖。同名草稿不會被覆寫。[requirements.txt](requirements.txt) 記錄目前只用 Python 標準庫，無須建立虛擬環境或安裝科學模擬套件。

<a id="tools"></a>
## 完整重建需要的工具

| 工具 | 版本或設定 | 哪一步會使用 |
|---|---|---|
| Bash、Git、一般 Unix 工具 | 建議 Linux | 執行腳本、取得指定版本的 Anatomy |
| Python | 3.9 以上，建議 3.12 | 草稿、文件組裝、科學算例及輸出驗證 |
| Node.js 與 npm | Node.js 20.10 以上，建議 24，npm 9 以上 | 執行繪圖及 Anatomy 工具。版本見 [.nvmrc](.nvmrc)、[package.json](package.json) |
| Chromium 或 Google Chrome | 可執行的桌面版，支援 headless | 上游線端檢查、PNG、互動測試。playwright-core 不附瀏覽器 |
| 字型 | 建議 Liberation Sans。重建繁中 PDF 建議 Noto Sans CJK TC | 字型不同會影響排版和 PNG 像素 |
| npm 套件 | playwright-core、pptxgenjs | 安裝腳本依 [package-lock.json](package-lock.json) 自動安裝 |
| Anatomy | MIT，固定 [1482e84](https://github.com/wheresryan22/anatomy/tree/1482e8469b0a9e0d8cc18ea2740a01423d29ae80) | 安裝腳本取得上游原始碼並驗證版本。不要自行覆蓋 anatomy/ |

**Debian 13** 可用以下指令準備系統工具。已有的工具不必重裝。不同發行版的套件版本不同，請以環境檢查結果為準。

```bash
sudo apt update
sudo apt install bash git python3 chromium fonts-liberation fonts-noto-cjk
```

Node.js 可從 [Node.js 官方下載頁](https://nodejs.org/en/download) 安裝 24 版與隨附的 npm。已安裝 nvm 的使用者在專案目錄執行 `nvm install && nvm use`，會讀取 .nvmrc。

**macOS 與 Windows** 的完整流程尚未實機驗證。macOS 可準備 Bash、Git、Python 3、Node.js 與 Google Chrome，支援搜尋預設的 Applications 路徑。Windows 建議在 WSL2 的 Linux 環境內安裝所有工具及 Linux 版 Chromium，避免混用 Windows 的瀏覽器路徑。

<a id="first-render"></a>
## 第一次重建一張圖

```bash
bash scripts/doctor.sh
npm run setup
npm run render -- plasma-v2
```

1. **檢查環境**　第一行會列出版本與瀏覽器位置。看到 `System prerequisites OK` 代表系統工具已就緒。這一步不下載套件，也可用 `npm run doctor`。
2. **安裝與自測**　第二行等同 `bash setup.sh`。需要連線 github.com 與 registry.npmjs.org。腳本用 `npm ci --ignore-scripts` 重建 node_modules，執行原始 Dial Indicator 範例及線端檢查，使用短暫的 127.0.0.1 隨機連接埠。正常應見 `line ends: 0 of 367`、`console: clean` 和 `Setup OK`。只有 npm ci 不會取得 Anatomy。
3. **取圖**　第三行會印出 `Preview:` 與 `Validation:` 的實際路徑。用瀏覽器開啟 preview.html，按「隱藏標註」。同目錄有 figure.svg、figure.png、場景副本及 validation.json。電漿蝕刻 v2 另有透明 art.svg 和 art.png。

每次預設在 `drafts/render.隨機碼/範例名稱/` 產生新副本。可用[場景副本改色教學](GUIDE.md#只改一張圖)比較兩版。drafts/ 不進 Git，請另存需要保留的成果。

| 想試什麼 | 指令 | 檔案影響 |
|---|---|---|
| 蝕刻分層圖 | `npm run render` | 預設 plasma-v2，新副本 |
| 蝕刻投影片 | `npm run render -- plasma` | 新副本，含 PPTX |
| KV Cache 工程版 | `npm run render -- kv` | 新副本，含 PPTX |
| KV Cache 主管版 | `npm run render -- executive` | 新副本，含 PPTX |
| 單元測試 | `python3 -m unittest discover -s tests -v` 與 `node --test tests/runtime.test.mjs` | 不重畫範例 |
| 指定自己的場景副本 | `npm run render -- --scene drafts/my.json --output drafts/result` | kv 或 plasma-v2 原生格式，輸出目錄須為新目錄 |
| 更新單一範例 | `npm run render -- kv --in-place` | **覆寫** kv/ 的同名輸出 |
| 完整回歸 | `npm test` 或 `bash test.sh` | **覆寫**四組範例的輸出及離線圖庫，先備份手改檔案 |
| 重建專案介紹 | `npm run overview` | **覆寫** docs/product/overview.pdf |

## 常見問題

| 訊息或症狀 | 處理方法 |
|---|---|
| 找不到 `package.json` 或 `scripts/doctor.sh` | 確認目前在專案根目錄且版本包含 feat/bootstrap 的變更。 |
| 找不到 Python 或有多個版本 | 腳本優先使用 python3，再找 python。可先 `export PYTHON=/完整路徑/python3`。驗證依賴 assert，請 `unset PYTHONOPTIMIZE`。 |
| 找不到瀏覽器 | 先執行 `command -v chromium` 或 `command -v google-chrome`。可用 `export CHROMIUM="/完整路徑/瀏覽器執行檔"` 指定，再跑 doctor。優先順序為 CHROMIUM、CHROME_PATH、PATH、macOS 預設路徑。 |
| Git 或 npm 連線失敗 | 確認網路允許 GitHub 與 npm registry，再跑 setup。若 anatomy/ 已存在但版本不符，先用 `git -C anatomy status` 檢查，保留自己的修改並另行備份，或用新的專案副本。 |
| 系統檢查通過但 Chrome 無法啟動或線端數為零 | doctor 只檢查可執行檔與版本。請確認環境允許啟動 headless 瀏覽器與本機 HTTP，再跑 setup。上游 Dial Indicator 的 0 of 0 會視為失敗。 |
| 不知道如何畫新題目 | 目前只有表中四個範例支援重建。可參考[新題目工作流程](GUIDE.md#new-figure)，請 Agent 撰寫該題的場景與繪圖程式。 |

需要求助時，請附作業系統、doctor 的輸出、失敗指令和第一段錯誤。分享前移除私人路徑、金鑰與內部資料。

## 選用的 ViennaPS 研究流程

要從 CPU 模擬建立溝槽截面，請依[獨立安裝與轉檔說明](engines/viennaps/README.md)執行。一般重建不會下載 ViennaPS、ViennaLS 或 VTK。
