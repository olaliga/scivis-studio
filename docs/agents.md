# 在 Codex、Claude Code 或 OpenCode 畫第一張圖

三個客戶端擇一即可。請使用能開啟本機專案並執行指令的程式助理。一般聊天網頁無法直接讀取電腦裡的專案。已經在 Codex Cloud 開啟此 repo 的使用者，可以直接用下方的提示。

## 1. 開啟專案

先依[安裝指南](../INSTALL.md#tools)備齊繪圖工具。另行安裝你選用的 [Codex](https://developers.openai.com/codex/cli/)、[Claude Code](https://code.claude.com/docs/en/overview) 或 [OpenCode](https://opencode.ai/docs/)。本庫不代裝 CLI、不綁模型，使用模型時依各自帳號、服務及用量計費。

```bash
git clone --branch feat/bootstrap https://github.com/olaliga/scivis-studio.git
cd scivis-studio
python3 scripts/check_agents.py
npm run setup
```

已下載專案就從專案根目錄執行後兩行。只想檢查 Skill 或規劃草稿時可略過 setup。

## 2. 選一個客戶端，在專案根目錄啟動

| 客戶端 | 終端機啟動 | 接著在對話框輸入 |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `codex` | `$scivis-studio 請照下方需求製圖。` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude` | `/scivis-studio 請照下方需求製圖。` |
| [OpenCode](https://opencode.ai/docs/skills/) | `opencode` | `請用 skill 工具載入 scivis-studio，依下方需求製圖。` |

將上表的開頭和以下需求合成**一則訊息**送出。先以已有案例確認流程。

> 用工程版 KV Cache 範例，保留三組舊 K/V 與一組新 K/V。請在副本重建，給我 PNG、SVG、驗證紀錄與實際路徑。不要修改原稿、提交 Git 或公開分享。

驗收時查看 `drafts/` 裡的新資料夾。確認 Prefill 的長度是 3，Decode 是 4。接著在同一對話要求「只把新增那一對 K/V 的方塊改成紫色，其他方塊與文字不動。保留兩版並告訴我改了哪些物件。」這項修改需要 Agent 處理，請檢查是否連帶改到共用配色。

想直接用自己的題目，將需求換成[新案例範例](../GUIDE.md#new-figure)。新題目需要 Agent 編寫場景、繪圖邏輯與測試。

## 3. 如何確認客戶端真的找到 Skill？

第一步的 `python3 scripts/check_agents.py` 只查專案檔案。要取得客戶端回報的清單，在終端機選擇已安裝的 CLI 執行。

```bash
python3 scripts/check_agents.py --probe claude
python3 scripts/check_agents.py --probe opencode
python3 scripts/check_agents.py --probe codex
```

也能在同一個 `--probe` 後列出多個 CLI。檢查需要 Git 與 Python，使用暫存 HOME 和只放指令、Skill 的測試專案，不會向模型送出繪圖提示。CLI 必須在 PATH 上。暫存目錄下 Codex 可能提示無法建立 helper aliases，請以最終的探索結果為準。

| Linux 已測版本 | 探索方式 | 取得唯一入口 | 模型產圖與修改 |
|---|---|---|---|
| Codex CLI 0.172.0-alpha.2 | app-server 的 skills/list | Passed | Not Tested |
| Claude Code 2.1.353 | 初始化回應的 commands 清單 | Passed | Not Tested |
| OpenCode 1.19.6 | opencode debug skill | Passed | Not Tested |

結果只涵蓋上述版本的預設專案探索。實際使用者設定、工作區信任、權限和模型是否主動選用 Skill 仍會影響結果。新版 CLI 若調整介面，需先核對原生命令，再判定失敗原因。

## 找不到入口時

- 先確認有 [.agents/skills/scivis-studio/SKILL.md](../.agents/skills/scivis-studio/SKILL.md)，從專案根目錄重開客戶端。請勿直接把 Skill 單檔搬到其他專案，繪圖依賴本庫的工具與資料。
- Claude Code 透過 `.claude/skills/scivis-studio` 相對目錄連結共用同一份 Skill。[CLAUDE.md](../CLAUDE.md) 匯入 [AGENTS.md](../AGENTS.md)。OpenCode 與 Codex 可直接讀取 .agents/skills/。
- 若 ZIP 解壓程式或 Windows 把連結轉成一般檔案，建議在支援符號連結的檔案系統重新 git clone，例如 WSL 的 Linux 家目錄。這不影響原本的圖庫和繪圖指令。
- 也可以直接貼上「請先讀取 AGENTS.md 和 .agents/skills/scivis-studio/SKILL.md，再依這兩份文件完成我的要求。」這是手動指定流程，驗收時要和自動探索分開記錄。

[跨客戶端評測設計](../benchmarks/agents.md) · [回首頁](../README.md)
