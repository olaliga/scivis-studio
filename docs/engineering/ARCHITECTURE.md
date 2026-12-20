# 工程盤點與目標架構

[安裝與第一次重建](../../INSTALL.md) · [工作清單](../../BACKLOG.md) · [產品與研究](../../ROADMAP.md)

第一次修改專案時，先分辨**輸入**（scene.json 與知識來源）、**繪製**（共用程式與個別標註）、**輸出**（SVG、PNG、HTML、適用的 PPTX）和**驗證**（check.log、validation.json）。四個範例保持原路徑，避免破壞既有 GitHub 圖庫與外部連結。

## 執行入口

| 入口 | 責任與邊界 |
|---|---|
| [setup.sh](../../setup.sh) | [doctor.sh](../../scripts/doctor.sh) 先查系統工具。[environment.sh](../../scripts/environment.sh) 集中 Python 選擇與 Anatomy 版本。[線端檢查](../../scripts/check-lines.mjs) 在本機臨時連接埠提供單一 HTML 給上游工具。 |
| [browser.mjs](../../scripts/browser.mjs) | 統一瀏覽器路徑，安裝前不必匯入 Playwright。兩種繪圖流程、圖庫測試、介紹 PDF 和混合實驗使用相同啟動介面。 |
| [render.sh](../../scripts/render.sh) | npm run render 依已知範例選繪圖與驗證程式。預設複製輸入到新的 drafts 子目錄，只有明確的 --in-place 才寫回範例。未知名稱在建立輸出前中止。 |
| [render.mjs](../../render.mjs) | 三個 16:9 場景共用 Anatomy、圖層及 PPTX 輸出。依範例名稱選擇[蝕刻標註](../../plasma/annotations.mjs)或 [KV 標註](../../kv/annotations.mjs)，核對 sceneId。直接呼叫仍會寫回範例。 |
| [cache-scene.py](../../cache-scene.py) | 舊版場景生成工具，會覆寫 kv、executive 輸入，日常重建不執行。T 固定 3，顏色仍沿用材料鍵名。[cache.mjs](../../cache.mjs) 保留原有匯入路徑。 |
| [plasma-v2/render.mjs](../../plasma-v2/render.mjs) | 獨立的分層插圖與透明素材。幾何與引線分屬不同座標。沒有投影片輸出。 |
| [verify.py](../../verify.py) 與 [v2 驗證](../../plasma-v2/verify.py) | 依不同格式核對 SVG、PNG、適用的 PPTX 及稽核紀錄。關閉 Python assert 時拒絕執行。 |
| [test.sh](../../test.sh) | 逐案呼叫 render.sh --in-place，執行 Python 和 Node 測試並重建與測試離線圖庫。應先備份手改輸出。 |

**新增場景時**，先以 [新題目工具](../../scripts/new_figure.py) 建立草稿。[指定場景指令](../../scripts/render_scene.py)只接受 kv、plasma-v2 原生格式。依 sceneId 選本庫 renderer，先建立唯讀投影、驗證輸入，在暫存目錄渲染並檢查，最後寫入新資料夾。其他格式仍需開發對應的轉接器與繪圖程式。

## 優先解決的相容性問題

| 欄位 | v1 與 KV | 蝕刻 v2 | 新場景介面方向 |
|---|---|---|---|
| 分類 | dataClassification | classification | 明確版本、分類和資料來源 |
| 幾何 | objects 中的八欄陣列 | section 參數衍生五個實體 | ID、幾何、轉換與圖層，保留原生參數 |
| 顏色 | 無 # 的六碼 | 含 # 的三色陣列 | 語意材質鍵搭配 renderer 專用樣式 |
| 尺度 | 世界座標與投影 | ions 前兩欄世界座標、末欄螢幕高度 | 分開 drawing units、螢幕 px 與科學量的值和單位 |
| 可編輯性 | SVG 群組、PPTX 註記與點陣底圖 | SVG 六層或純圖四層 | 按輸出記錄可編輯物件、共享屬性和不可拆的素材 |

## 目標資料流

1. **需求與知識**　文字、文件或資料先形成 brief。按主張紀錄來源、假設與不確定性，原始機密不進公開庫。
2. **圖像計畫**　選受眾、必須保留的關係、圖形種類及可編輯要求。檢索以構圖需求為主，分開記錄參考風格與科學證據。
3. **場景**　先建立科學物件及關係。每個 renderer 讀取場景的投影，複雜幾何保留原始程式。保留未知原生欄位，不能降級時回報不支援。
4. **繪製與合成**　純程式路徑預設可運作。生成草稿需另存，混合版只允許指定素材圖層。每個素材附來源、權利狀態、用途、投影、可替換性。RDKit、ViennaPS、PyTorch 分別只對適用的結構、模型、數值負責。
5. **驗證與編輯**　結構 → 科學約束 → 幾何 → 渲染 → 視覺與編輯測試 → 人審。修改時用物件 ID、原值與新值，先預覽連帶影響，在副本重驗再接受。預設最多兩輪自主修補，未通過保留失敗紀錄。
6. **交付**　每個專案保存需求、知識、資料、繪圖程式、可檢視成品與驗證報告。版本控制由使用者的工作區處理。瀏覽器、CLI 和 Agent 應共用同一份場景。

### 已建立的唯讀介面 SCV-003

從兩個不同格式各選一張圖，建立唯讀 adapter。測試明確的 sceneId、schemaVersion、domain、audience、dataClassification，及物件 id、type、layer、geometry、style、scientificProperties、relationships、provenance、editableProperties。要求拒絕重複 ID、懸空關係與無單位的物理量。先對照 adapter 前後相同的幾何與圖層，再做局部修改。保留原始 Anatomy source。不能以新檔案覆寫既有 JSON 來避開相容性測試。
