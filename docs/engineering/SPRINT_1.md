# Sprint 1 · 讓同一張圖可以驗證、改色、重建

**這輪已交付四個工作包，等候審閱。** 產品線建立物件核對方式，研究線用同一道蝕刻題實測四種出圖方法。[試驗結論與限制](../research/ETCHING_01.md) · [PR #1](https://github.com/olaliga/scivis-studio/pull/1)

| 工作包與負責角色 | 驗收證據 | 交給下一位工程師 |
|---|---|---|
| [#3 場景開發](https://github.com/olaliga/scivis-studio/issues/3) · SCV-003、008 | [格式和轉接器](../../schemas/README.md)可讀回兩種原生場景。[6 個測試](../../tests/test_scene_graph.py)含單位、尺寸、重複 ID 和無效引用 | SCV-007 使用原生副本，先檢查再重建。唯讀投影不接受直接寫回 |
| [#4 研究整合](https://github.com/olaliga/scivis-studio/issues/4) · SCV-019、020、022 | [比較紀錄](../research/ETCHING_01.md)與[重跑腳本](../../research/etching.mjs)。A、D 通過物件隔離，B、C 的 PNG 無法單選遮罩 | 取用 #5 的構圖清單與 #6 的輸入紀錄。下一題 KV Cache 要測重用關係與改色，保留未通過樣本 |
| [#5 視覺驗證](https://github.com/olaliga/scivis-studio/issues/5) · SCV-015、016、018 | [三條主張與 SVG 位置](../../research/visual/etching.json)，[6 個測試](../../tests/test_visual.py)抓反向箭頭、裁切與缺件 | 讀者先答題再看檢查表。KV 另做資料流檢查，不可直接套用蝕刻箭頭幾何 |
| [#6 評測開發](https://github.com/olaliga/scivis-studio/issues/6) · SCV-021、022 | [凍結與報告工具](../../benchmarks/trials/README.md)，[5 個測試](../../tests/test_trials.py)。能保留未知費用與未測項 | 補素材指紋核對與公開權利檢查。目前紀錄欄位無法授予散布權 |

## 下一輪可以直接開工

1. **產品 · SCV-007**　讓使用者指定自己的 scene.json 副本和全新的輸出資料夾。先支援 plasma-v2、kv。沿用既有 `npm run render -- kv` 等指令。拒絕覆寫和未知格式，錯誤指出物件及原因。測試副本改色、原稿未變、乾淨環境可重建，輸出 SVG、PNG 與驗證紀錄。
2. **研究 · SCV-022、016、020**　用 `python3 benchmarks/trials/run.py init kv-cache drafts/kv-01` 凍結下一題。K、V 各從 3 變 4，六個舊格不動，只改兩個新格。檢查 token 4 的取樣先後、新 query 能看四個位置及未快取 Q。A、D 核對物件與容量，B、C 檢查主張遺漏及方向。無可用模型時保留未測原因。
3. **科學與體驗 · SCV-008、011、012、013**　準備卷積視窗與吸附位點兩個向量案例。觀察新使用者能否從 [GUIDE](../../GUIDE.md#new-figure) 用自己的題目建立需求，分開記錄到初稿與到接受的時間。專業人審與產品接受由對應人員另行確認。

每次交接附上輸入版本、指令、原稿與差異、測試結果和未驗收項。持續使用 feat/bootstrap 與 PR #1。以 [PRD](../product/PRD.md) 作為發行條件。各工作包完成不等於 v0.1 可發行。
