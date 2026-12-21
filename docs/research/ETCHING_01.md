# 蝕刻試驗 01 · 哪些圖可以只改遮罩？

**建議保留 A 作為可編輯交付，繼續用 C 找出構圖問題。** A 和 D 都能只改兩條遮罩。D 增加一層光影，SVG 約為 A 的 81 倍，目前沒有讀者測試能證明值得增加這個檔案大小。B、C 可用來看構圖，交付前仍需重建可編輯物件。

這是一題、每組一次的可行性試驗。工程師要能說明「哪裡會被蝕刻？離子與中性粒子各自扮演什麼角色？」再把兩側遮罩改成紫色，保持其他物件不動。依據[固定題目](../../benchmarks/cases.json)和[矽表面反應資料](../../plasma/knowledge.md)，屬原理示意，沒有模擬或量測數據。

## 看到了什麼

| 方法 | 本輪輸入與產物 | 檢查結果 |
|---|---|---|
| A 程式繪製 | 用固定版本 Anatomy 重建 [plasma-v2](../../plasma-v2/scene.json)。只加白邊至 1520 × 1140 | 兩個版本各有 6 個 Ar⁺ 撞擊中心落在可見底面，保留 10 個文字元素。共用色盤改動只影響兩個遮罩物件 |
| B 直接生成 | 將 etching.brief 原文送給內建圖片工具一次，無參考圖。保留 1448 × 1086 首稿 | 最右藍色箭頭被遮罩擋住，無法確認落點。右側紫色箭頭的起點也不清楚。PNG 無獨立遮罩 |
| C 規劃與審查 | 同一工具與題目，另加[構圖清單](../../research/visual/etching.json)整理的文字指示。只送文字，修正時只附自己的 C 首稿 | 首稿的 Product 文字切斷最右藍色軌跡。修正一次後文字移至上方，軌跡可追到槽底，新引線仍穿過軌跡。兩稿均為 1448 × 1086 PNG，無獨立遮罩 |
| D 混合圖層 | 使用 A 的場景，另生成藍灰光影 PNG。Lighting 層不透明度 22%，裁切範圍取自矽剖面正面 | SVG 從 26,637 增至 2,162,250 bytes。改色前後移除 Lighting 都能逐位元組還原對應的 A。光影本身只能整層替換 |

**局部修改的證據**　把 palette.mask 的三色替換為 `#e5dcff`、`#a690ea`、`#574297`，重建後再把 SVG 內這三色還原，A 和 D 都與各自修改前的 SVG 完全一致。另比較[場景投影](../../schemas/README.md)，11 個物件中只有 `mask-left` 和 `mask-right` 改變。此為原始場景修改測試。遮罩改紫後與產物色系接近，仍需檢查讀者能否辨認。

**檢查邊界**　下表的「執行」只代表取得產物與紀錄，「編輯」只看本題的物件隔離。B、C 的遮擋觀察來自 Agent 目視。A、D 的結構檢查只驗撞擊中心、特定箭頭和標註等，無法保證整條路徑都清楚。讀者、獨立專家、實機 iPhone、Inkscape 與 PowerPoint 存檔重開均尚未測試。

輸入 SHA-256 `914224ac7dc0b4d4f2ee6e576dc5185f48776b676ab6f9073fa26d49a896d021`

凍結案例的 Git revision `fa66fc3f760257a698fc6abac8fed444b0f3f73d`

| 方法 | 執行 | 讀者 | 專家 | 編輯 | 秒 | 新增 USD | 素材筆數 | 備註 |
|---|---|---|---|---|---:|---:|---:|---|
| A 程式繪製 | Passed | Not Tested | Not Tested | Passed | 未知 | 未知 | 2 | 重建既有模板，兩側遮罩獨立於其他物件 |
| B 直接生成 | Passed | Not Tested | Not Tested | Failed | 未知 | 未知 | 1 | 右側離子箭頭遮擋，單層 PNG |
| C 規劃與審查 | Passed | Not Tested | Not Tested | Failed | 未知 | 未知 | 2 | 修正文字遮擋，引線仍交叉，單層 PNG |
| D 混合圖層 | Passed | Not Tested | Not Tested | Passed | 未知 | 未知 | 3 | 移除 Lighting 還原 A，光影本身是點陣圖 |

執行與人審分開記錄。未知時間及費用不當作零，單輪不計總分或排名。

## 重跑方式

在專案根目錄完成[完整安裝](../../INSTALL.md)，使用新的資料夾凍結案例。保留第一個指令印出的紀錄目錄和第二個指令印出的重建目錄。

```bash
python3 benchmarks/trials/run.py init etching drafts/etching-02
node research/etching.mjs
python3 benchmarks/trials/run.py report drafts/etching-02
```

[重建腳本](../../research/etching.mjs)預設只產出 A、A-edit、其原始場景與 report.json。若要一起重跑 D，可改用 `node research/etching.mjs /path/to/lighting.png` 傳入自己有權使用的 PNG。每次執行都產生全新的 drafts/etching-replay-* 目錄。自行換素材時需重記指紋，結果會不同。腳本不呼叫模型。B、C 目前由操作者另行執行。依[紀錄說明](../../benchmarks/trials/README.md)把各組的檔案、來源與結果填入紀錄目錄後再次執行 report。空紀錄會維持 Not Tested。

## 來源與限制

- 凍結版本為上表的 Git revision。試驗腳本後續收錄於 [326413c](https://github.com/olaliga/scivis-studio/commit/326413cad3e759c3e4a1adf823dd5cd0938d1b48)。Anatomy `1482e8469b0a9e0d8cc18ea2740a01423d29ae80`、Node 24.22.3、Chromium 156.0.8078.79、Python 3.12.14。
- B、C 及 D 的光影使用內建 image_gen。底層模型版本、種子、實際用量與增量費用未知。只記錄一次產出，保留失敗和修正稿。素材權利未完成公開審查，圖檔和含圖的 SVG 只留在工作區。可核對下列 SHA-256。
- [先前試作](PILOT.md)的 B 與 D0 不計入本輪。A 沿用既有模板，B、C 是新生成，D 依賴 A。此輪不能估算從空白到驗收的總工時，亦未控制不同模型版本或畫素尺寸。
- 下一輪先以 KV Cache 複驗資料流和改色，再補 CNN、吸附。各組至少三份獨立樣本、方法隱藏的讀者測試、領域審查、相同計時及用量紀錄完成後，才依[共用規則](../../benchmarks/README.md)討論趨勢。

| 產物 | SHA-256 |
|---|---|
| A.svg | `06bf52ff4a7f241f1009835e78ce92a4b9c50105f9def21b29a51709a7410242` |
| A-edit.svg | `e7d9e67da0e5b8e90ae496bb75aa46a455b3303470350f722bdda5f1baf40521` |
| B.png | `41ea550de598ad4d33d1dd683aab6a397acd2193aa984d9dd7e4c8263de43639` |
| C0.png | `dfddcc563b9524cfa5f0c13decf57677866a5a99c64b5c6319f83a44ad314848` |
| C1.png | `a03309fb9f717c6bc42dc03621efe3ee4b4811fe97b0dfa39f53312d5fa5ae8c` |
| light.png | `d94da19ae5df7e325d69b91663537f08ad65290b7638046d60d3befb7ec7475c` |
| D.svg | `ed12f04ea8d9a2c8119809c7980ce0c87fc264a0edf4043c2ef9d9b6ceb74291` |
| D-edit.svg | `40e12ca2fea465af8f462400fcafe3978d16f79efbd17a8c8f4b0632bf03f569` |
