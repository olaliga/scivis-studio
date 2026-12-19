# 工程盤點與目標架構

盤點基準為 [18f6dfb](https://github.com/olaliga/scivis-studio/tree/18f6dfb)。下表列出該版本已存在的能力。新實驗與未完成工作見[工作清單](../../BACKLOG.md)。

| 現有入口 | 可以重用 | 限制與優先處置 |
|---|---|---|
| [setup.sh](../../setup.sh)、[lines.sh](../../lines.sh) | 固定 MIT Anatomy 版本，官方小範例及線端測試 | Linux Chromium，首次需聯網。確認載入正確頁面且端點數大於零 |
| [render.mjs](../../render.mjs) | Anatomy 投影、靜態實體審核、SVG、PNG、HTML、PptxGenJS | 以資料夾名稱選 plasma 或快取。其他目錄會走快取分支。文字及箭頭使用流水編號。不可拿來渲染任意新 scene |
| [cache.mjs](../../cache.mjs)、[cache-scene.py](../../cache-scene.py) | 兩種受眾共用張量與形狀檢查 | T 固定 3，顏色借用材料鍵名。重建兩份 JSON 會覆寫修改。抽出 K/V 語意與圖樣 |
| [plasma-v2/render.mjs](../../plasma-v2/render.mjs) | 五個實體、分層 SVG、透明素材、窄螢幕按鈕 | 額外剖面覆蓋與固定引線分屬不同座標。攝影機移動要重審。沒有投影片輸出 |
| [verify.py](../../verify.py)、[v2 檢查](../../plasma-v2/verify.py) | SVG XML、尺寸、唯一 ID、PPTX 結構、放大鏡範圍 | 手動編輯只測部分 XML，幾何稽核只涵蓋實體。舊報告須搭配本次 log，Python 不可用 -O 跳過 assert |
| [test.sh](../../test.sh) | 重建現有四組產物及驗證 | 寫回同名檔案。測試前另存手改輸出，建議在乾淨副本執行 |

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

### 下一個介面實驗 SCV-003

從兩個不同格式各選一張圖，建立唯讀 adapter。測試明確的 sceneId、schemaVersion、domain、audience、dataClassification，及物件 id、type、layer、geometry、style、scientificProperties、relationships、provenance、editableProperties。要求拒絕重複 ID、懸空關係與無單位的物理量。先對照 adapter 前後相同的幾何與圖層，再做局部修改。保留原始 Anatomy source。不能以新檔案覆寫既有 JSON 來避開相容性測試。
