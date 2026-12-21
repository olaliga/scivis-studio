# SCV-014 · PaperBanana 可借鑑的部分

**結論**　先要求 Agent 明確寫下圖要傳達的關係，再讓它看最終像素比對這份清單。採用獨立的可編輯性驗證，避免把視覺整潔等同科學正確。

## 研究邊界

- 讀取 Zhu 等人 [arXiv:2601.23265v2](https://arxiv.org/abs/2601.23265v2) 第 3–6、9 節及[官方專案頁](https://dwzhu-pku.github.io/PaperBanana/)。檢視作者庫 [b6291c9](https://github.com/dwzhu-pku/PaperBanana/tree/b6291c999bd2318c02fd8ce63ed24b0ea36fa811) 的原始碼與提示處理。未執行其安裝腳本、未使用其資料集或付費服務。
- 論文主評測有 292 個 NeurIPS 2025 方法圖案例。比較忠實、簡潔、可讀、美觀，先判忠實與可讀。VLM 相對人類參考圖的勝負分數無法推論半導體機制正確率、物件可編輯性或重建成功率。
- 消融實驗中加入 Stylist 後，簡潔和美觀提升，忠實度指標下降 8.5，Critic 可補回部分落差。避免讓風格調整直接刪除必要技術資訊。論文圖表亦有 Matplotlib 程式路徑。作者在 §9 指出點陣圖難以事後編輯。

## 從原始碼到本專案的決策

| 角色與查核位置 | 觀察 | SciVis 初始做法 | 驗收 |
|---|---|---|---|
| [Retriever](https://github.com/dwzhu-pku/PaperBanana/blob/b6291c999bd2318c02fd8ce63ed24b0ea36fa811/agents/retriever_agent.py) | 依圖種與參考集合檢索，缺檔可退回無參考 | 先用本庫剖面與對照圖作參考，記錄選取依據及缺項 | 無參考時仍能建立需求，不能假裝查到資料 |
| [Planner](https://github.com/dwzhu-pku/PaperBanana/blob/b6291c999bd2318c02fd8ce63ed24b0ea36fa811/agents/planner_agent.py) | 用內容與溝通目標組織圖像描述 | 將使用者問題、來源、必備關係與物件分開 | 規劃前後逐條比對 mustShow |
| [Stylist](https://github.com/dwzhu-pku/PaperBanana/blob/b6291c999bd2318c02fd8ce63ed24b0ea36fa811/agents/stylist_agent.py) | 以指南約束版面、箭頭、字體與配色 | 樣式可變，保留語意與必要單位 | 去掉顏色後仍能辨別用途 |
| [Visualizer](https://github.com/dwzhu-pku/PaperBanana/blob/b6291c999bd2318c02fd8ce63ed24b0ea36fa811/agents/visualizer_agent.py) | 從描述產生視覺輸出 | 量化內容優先程式化。生成圖先存成探索稿 | 追溯每個數據點，列出點陣圖層 |
| [Critic](https://github.com/dwzhu-pku/PaperBanana/blob/b6291c999bd2318c02fd8ce63ed24b0ea36fa811/agents/critic_agent.py) | 根據當輪圖像及描述回傳建議與新版描述 | 保存物件 ID、錯誤類型、證據、修正與驗證差異。自主修補最多兩次 | 用已知錯誤注入測試，未修復就退回審查 |

論文的多角色協作是研究參考。目前由單一 Agent 配合腳本執行部分職責。尚未量測多角色的增益，也未啟用自動模型呼叫。

## 授權與成本

上游根目錄 [LICENSE](https://github.com/dwzhu-pku/PaperBanana/blob/b6291c999bd2318c02fd8ce63ed24b0ea36fa811/LICENSE) 為 Apache-2.0，[Skill 標頭](https://github.com/dwzhu-pku/PaperBanana/blob/b6291c999bd2318c02fd8ce63ed24b0ea36fa811/skill/SKILL.md) 另標 MIT-0 並列出供應商金鑰需求。[README Disclaimer](https://github.com/dwzhu-pku/PaperBanana/blob/b6291c999bd2318c02fd8ce63ed24b0ea36fa811/README.md#disclaimer) 提及工作流程專利申請與商用疑慮，未核實專利狀態、範圍或對本案的適用性。這是研究風險紀錄。未複製上游程式、提示、圖像或資料集。若考慮納入正式產品或商用，先逐項確認權利與組織政策。
