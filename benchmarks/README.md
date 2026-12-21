# 四領域共用評測

[建立四組試驗紀錄](trials/README.md) · [蝕刻試驗 01 結果](../docs/research/ETCHING_01.md) · [KV Cache 試驗 01 結果](../docs/research/KV_01.md)

[跨 Agent 評測](agents.md)沿用以下案例與門檻，另記客戶端及模型差異。

讀取 [cases.json](cases.json) 的 brief、question、mustShow、edit、source，記錄 Git revision 後凍結。每個比較組共用同一份技術事實、使用者意圖、工程受眾、可見元素及尺寸要求。改需求時建立新一輪，保留失敗樣本。用 `python3 scripts/new_figure.py trial-01 --case etching` 建立試驗草稿。

| 案例 | 核對方法 | 目前可驗證 | 尚不能推論 |
|---|---|---|---|
| etching | [Si 與 Cl 原子、Ar⁺ 同時入射研究](https://www.osti.gov/biblio/3001885) | 開口座標、投影落點、[v2 圖解](../plasma-v2/figure.svg) | 速率、側壁形狀、遮罩選擇比 |
| kv-cache | [單層動態快取](https://huggingface.co/docs/transformers/cache_explanation) | 工程與主管版共用幾何，K/V 各由 3 增至 4，顯示形狀一致 | 實測加速、分組查詢、滑動視窗 |
| convolution | [PyTorch Conv2d](https://docs.pytorch.org/docs/2.16/generated/torch.nn.Conv2d.html) 採互相關，核不翻轉 | 5×5，核 3×3，步長 2。每邊 floor((5−3)/2)+1 = 2。第一格 (1−3)+(6−8)+(11−13) = −6 | 只驗算題目，未執行 PyTorch，尚無圖。四格都相同，仍須檢查視窗座標 |
| adsorption | [Nix 的 Langmuir 位點假設](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Surface_Science_(Nix)/03%3A_The_Langmuir_Isotherm/3.02%3A_Langmuir_Isotherm_-_derivation_from_equilibrium_considerations) | 8 個等價位點，2、4、7 被佔用，θ = 3/8。2 個氣相 M 不計。拒絕重複與越界位點 | 此為自訂快照，沒有平衡常數、動力學或實測吸附量，尚無圖 |

## 實驗設計

| 組別 | 可用資訊與工具 | 如何比較 |
|---|---|---|
| A 程式繪製 | 場景、Anatomy 或精確 SVG | 保留原生來源。已存在的舊圖只能作回顧參考，不能把製作時間算成零 |
| B 直接生成 | 只交付固定 brief，不傳舊圖，不做第二次修正 | 記下第一張的輸出、尺寸、模型可見資訊及錯漏 |
| C 規劃與審查 | 與 B 同一可用模型與題目，加構圖參考、必要關係清單與審圖回饋 | 保留首稿及每輪修改，最多兩次修正。這是自訂試驗，不代表重現原作者系統 |
| D 混合圖層 | 以 A 的幾何、箭頭和文字為基礎，只允許有來源的非定量材質或光影使用生成素材 | 指定圖層與遮罩，移除或替換素材後比對其餘物件與科學量，公開前核對權利 |

C 組若繼續用程式重建入選構圖，另存該版本與追加工時。B/C 審圖效果比較使用重建前的稿件，完整交付評估則包含重建、修改與重驗。D 組成品保留獨立素材層。詳見[研究路線圖](../RESEARCH_ROADMAP.md)。

四組可選工具不同，應分開回答 B/C 的規劃效果、A/D 的素材效果、以及整體交付成本。至少三次獨立樣本才報告比較趨勢，仍須列樣本數與範圍。若模型版本、配額或種子無法查得，標記未知及可比性限制，不用假資料補齊。無額外付費授權時跳過需付費的組別。人工評審隱藏方法名稱、打散順序，先讓讀者回答 question，再揭示 mustShow。

## 計分與淘汰

先檢查主張與來源。方向相反、遺漏核心關係、錯誤鍵結、量綱或數據失真直接 Failed。核心物件不能獨立編輯的圖只保留為視覺研究。人審未完成標示 Not Tested。任何缺分項禁止產生總分。

| 項目 | 權重 | 0 至 5 分的依據 |
|---|---:|---|
| 科學正確 | 30% | 領域審查者逐條核對，5 × 通過項數 / 必備項數。重大錯誤另行淘汰 |
| 視覺品質 | 25% | 讀者答對主問題、無遮擋、文字可讀、風格一致、構圖精簡，各 1 分 |
| 手動編輯 | 25% | 文字、單一圖形、色彩、箭頭、存後重開各 1 分。無法提供指定編輯即未達該項 |
| AI 局部修改 | 10% | 5 × 只改指定目標且重驗通過的比例 |
| 速度 | 5% | 完成並驗收的組別中，5 × 同題最短驗收時間 / 本次驗收時間 |
| 成本 | 5% | 同題新增費用最低者 5 分，最高者 0 分，中間線性內插；全相同均 5 分。另列訂閱及用量 |

加權分數 = 各項分數 ÷ 5 × 對應百分點後加總。拒絕或未完成的案例仍保留原因與已投入時間，不得從失敗統計移除。這些是本專案的暫定門檻，未校準。

## 保存證據

每次複製 [run-template.md](run-template.md) 到新試驗目錄，和提示、來源、產物或檔案指紋、原始輸出、修正前後差異一起保存。確認有權公開才提交。執行 [tests/test_benchmarks.py](../tests/test_benchmarks.py) 的單元測試可檢查固定題目與現有圖的部分約束，不能替新圖打分。
