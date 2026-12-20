# Engineering backlog · v0.1 起步

SCV 是專案任務編號。GitHub 工作單與證據見 [Sprint 1 交接](docs/engineering/SPRINT_1.md)。**產品下一項 SCV-007，研究同步 SCV-022 KV Cache。** 科學案例 SCV-011、012 與首次使用測試 SCV-013 可獨立開始。依賴欄為整合前置。

「完成」只指該列交付物通過所列檢查。「進行中」已有部分實作或證據。「可開始」已有明確輸入。「待整合」需先確認介面。「候選」需另行評估。角色代碼見 [ROADMAP](ROADMAP.md)。由負責該線的實作者交付及執行測試；科學審查和產品驗收另列。

## Product Track

| 任務 | 線 / 優先 | 狀態 | 依賴 | 可驗收交付或結案證據 |
|---|---|---|---|---|
| SCV-001 產品與開發規範 | 全 / P0 | 完成 | — | [願景](docs/product/PRODUCT_VISION.md)、[PRD](docs/product/PRD.md)、工作清單與 [Agent 規則](AGENTS.md) 可導向下一項 |
| SCV-002 既有能力盤點 | D / P0 | 完成 | — | [逐檔入口、相容性差異與缺口](docs/engineering/ARCHITECTURE.md) |
| SCV-003 最小場景格式 | D / P0 | 完成 | 002 | [唯讀格式與兩份轉接器](schemas/README.md)，[正反例](tests/test_scene_graph.py)及四組舊場景回歸通過。尚無通用寫回 |
| SCV-004 科學插圖 Skill | A / P0 | 進行中 | 005、007、008 | [三個 CLI 的 Skill 探索](docs/agents.md)通過。待自然語言自動選用、兩個陌生主題、重建與修改 |
| SCV-005 建立圖稿專案 | A / P0 | 完成 | 001 | [產生器](scripts/new_figure.py)支援自由主題與四題，建立四個規劃檔、拒絕覆寫及非法路徑。[測試](tests/test_drafts.py) |
| SCV-006 共用元件 | D / P1 | 待整合 | 003 | 至少一個元件跨兩場景重用，提供預設樣式、科學約束、範例、來源與編輯範圍 |
| SCV-007 統一繪圖指令 | E / P0 | 進行中 | 003 | [單圖入口](scripts/render.sh)可隔離重建四個範例，拒絕未知名稱。待支援指定場景與輸出目錄、驗證未知格式 |
| SCV-008 科學驗證 | C / P0 | 進行中 | 003、022 | [物件、引用與單位](scripts/scene_graph.py)及[固定題目](tests/test_benchmarks.py)已檢查。待依新圖的資料來源、分類與領域分流 |
| SCV-009 編輯與匯出 | D / P0 | 進行中 | 003、006 | [蝕刻共享配色](docs/research/ETCHING_01.md)已驗證。待跨圖至少十次局部修改、PPTX 範圍檢查及實際應用程式另存重開 |
| SCV-010 作品圖庫 | E / P1 | 進行中 | 022 | [手機版](gallery/)、離線版及可選本機 ZIP 下載。已測 Chromium 觸控與檔案比對，待四領域成品與實機測試 |
| SCV-011 CNN 圖解 | C / P0 | 可開始 | 022 | 依 convolution 題目製作 SVG、PNG 與來源。四個輸出座標與視窗起點均須驗算，測一次改框線 |
| SCV-012 吸附圖解 | C / P0 | 可開始 | 022 | 依 adsorption 題目製作 SVG、PNG 與來源。SVG 數出 8 位點與 3 佔用，移動氣相分子不改覆蓋率 |
| SCV-013 陌生使用者驗收 | E / P0 | 待整合 | 004、009、010 | [安裝指引](INSTALL.md)與[新題目入口](GUIDE.md#new-figure)已補上。待全新工作區、兩個未實作主題，時間、修改成功率、人工評語與阻塞點完整記錄 |

## Research Track

[四種方法與七條研究線](RESEARCH_ROADMAP.md)記錄假設、驗證方式與需求觸發條件。SCV-001 的[介紹講稿](docs/product/INTRO.md)與[產品版本規劃](ROADMAP.md)已整理，SCV-022 已有單題紀錄，尚無排名。

| 任務 | 線 / 優先 | 狀態 | 依賴 | 要驗證的問題與結案條件 |
|---|---|---|---|---|
| SCV-014 PaperBanana 研究 | A / P0 | 完成 | — | [論文、指定版本原始碼、授權與取捨](docs/research/PAPERBANANA.md)。研究範圍不含重現上游模型 |
| SCV-015 參考圖庫 | B / P0 | 進行中 | 014 | [兩份本庫參考](research/visual/etching.json)已記錄用途與限制。待有無參考的閱讀比較及權利審查 |
| SCV-016 構圖規劃 | A / P0 | 進行中 | 005、022 | [蝕刻閱讀順序](research/visual/etching.json)已對應三條主張與物件。待兩個陌生主題複驗 |
| SCV-017 風格規範 | B / P1 | 待整合 | 015、016 | 同一主張產出兩種受眾版本。審閱前後必要資訊、灰階辨識與標註可讀性 |
| SCV-018 審圖與修復 | A / P0 | 進行中 | 016、008 | [反向箭頭及越界負例](tests/test_visual.py)通過。[C 修正一次](docs/research/ETCHING_01.md)。待跨題測試與兩輪停止機制 |
| SCV-019 可選生成器 | B / P0 | 進行中 | 021 | P0 [B、C 試跑](docs/research/ETCHING_01.md)。正式供應商整合列 P1，未設定時保留離線流程，超額或未授權不得呼叫 |
| SCV-020 混合合成 | B / P0 | 進行中 | 021、022 | [生成光影](docs/research/ETCHING_01.md)通過移除與改色隔離。待 KV 複驗、閱讀比較及跨工具重開 |
| SCV-021 素材來源管理 | D / P0 | 進行中 | 002 | [試驗紀錄](benchmarks/trials/README.md)保存來源與權利。待自動核對素材指紋及攔截未獲授權的公開輸出 |
| SCV-022 四領域基準 | 全 / P0 | 進行中 | 001 | [蝕刻四組各一例](docs/research/ETCHING_01.md)。下一題 KV Cache。待完整四領域基準、獨立重複與人審 |
| SCV-023 圖像轉可編輯物件 | D / P2 | 候選 | 009、021 | 以有原始場景的圖量測還原文字、群組、箭頭關係和人工修正分鐘數，對照直接重建 |
| SCV-024 跨 Agent 評測 | A / P1 | 進行中 | 004、013、022 | [同題試驗設計](benchmarks/agents.md)與探索檢查完成，待固定條件比較模型交付品質、時間與費用 |

### 任務交付

更新狀態及可定位的證據。每次報告列 SCV ID、交付連結、測試狀態、尚未驗證項、下一項和需產品負責人決定的事。涉及新服務、付費或公開第三方資料先停下該操作，其他工作可繼續。
